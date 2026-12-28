"""Two calls per card: today's prompt writes the draft, then a second call corrects it the way the client did.

Usage: uv run python test/correct.py LABEL QUESTION[,QUESTION] --model NAME [--runs 2]
All four parts are rewritten. Results go to test/runs/LABEL.json, never to Supabase.
"""

import argparse
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]

import agent as app  # noqa: E402
from try_prompt import HELD_OUT, MAX_CARDS, MAX_SPEND, QUESTIONS, RUNS, one_card, without_example  # noqa: E402

DRAFT = (HERE / "love_joy_v51.md").read_text(encoding="utf-8")
CORRECT = (HERE / "correct" / "correct.md").read_text(encoding="utf-8")
# Client comments in section 5 that come from feedback on a test question, by how the line starts.
COMMENTS_ON = {
    "team": ['- "Go beyond accepting'],
    "bed": ['- "Do not stop at', '- "Wherever possible', '- "The finishing line'],
}


def load(name: str) -> tuple[str, str, str]:
    """The question and both prompts. A question the client answered is taken out of both first."""
    if name not in HELD_OUT:
        return QUESTIONS[name], DRAFT, CORRECT
    number = HELD_OUT[name]
    draft, question = without_example(DRAFT, number)
    prompt = re.sub(rf"^## {number}\. .*?(?=^## \d+\. |\Z)", "", CORRECT, flags=re.M | re.S)
    for start in COMMENTS_ON.get(name, []):
        prompt = re.sub(rf"^{re.escape(start)}.*\n", "", prompt, flags=re.M)
    return question, draft, prompt


def correct(question: str, draft: dict, prompt: str, model) -> dict:
    """The corrected card, made by the app's own code. A draft about safety is returned as it is."""
    if "practise" not in draft:
        return {"card": draft, "route": "draft kept for safety", "cost": 0}
    card = app.LoveJoyCard(**{name: "" for name in app.LoveJoyCard.model_fields} | {k: v for k, v in draft.items() if k in app.LoveJoyCard.model_fields})
    if app.is_safety_draft(card):
        return {"card": draft, "route": "draft kept for safety", "cost": 0}
    result = app.correct_love_joy(question, card, prompt, model)
    return {
        "card": result.output.model_dump(),
        "route": "corrected",
        "cost": app.run_cost(result) or 0,
        "retries": app.retry_reasons(result.all_messages()),
    }


def both(name: str, model: str) -> dict:
    question, draft_prompt, correct_prompt = load(name)
    first = one_card(draft_prompt, question, False, model, None)
    base = {"name": name, "question": question}
    if "card" not in first:
        return base | first
    try:
        second = correct(question, first["card"], correct_prompt, model)
    except Exception as error:
        second = {"error": f"{type(error).__name__}: {error}", "cost": 0.02}  # billed but unknown, so counted high
    return base | second | {"draft": first["card"], "cost": second["cost"] + (first["cost"] or 0)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("label")
    parser.add_argument("questions")
    parser.add_argument("--model", required=True)
    parser.add_argument("--runs", type=int, default=1)
    args = parser.parse_args()

    ledger = RUNS / "spent.json"
    spent = json.loads(ledger.read_text())
    names = [name for name in args.questions.split(",") for _ in range(args.runs)]
    if spent["cost"] >= MAX_SPEND or spent["cards"] + len(names) > MAX_CARDS:
        sys.exit(f"Stopped: the limit is ${MAX_SPEND} and {MAX_CARDS} cards. Used: {spent}")
    # One process per card, because one_card changes the app's prompt for its whole process.
    with ProcessPoolExecutor(max_workers=6, max_tasks_per_child=1) as pool:
        results = list(pool.map(both, names, [args.model] * len(names)))
    (RUNS / f"{args.label}.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    drafts = [{"name": r["name"], "question": r["question"], "card": r["draft"]} for r in results if "draft" in r]
    (RUNS / f"{args.label}_draft.json").write_text(json.dumps(drafts, indent=2, ensure_ascii=False), encoding="utf-8")
    spent["cost"] += sum(r["cost"] or 0 for r in results)
    spent["cards"] += len(results)
    ledger.write_text(json.dumps(spent))
    for r in results:
        print(f"\n### {r['name']} [{r.get('route')}] cost=${r['cost']:.4f} retries={len(r.get('retries', []))}")
        print("error:", r["error"]) if "error" in r else None
        for field in ("hook", "expanded", "practise", "closing"):
            print(f"  draft {field}: {r.get('draft', {}).get(field)}")
        for field, value in r.get("card", {}).items():
            if field in ("missed", "meaning", "hook", "expanded", "practise", "closing"):
                print(f"{field}: {value}")
    print(f"\nTotal so far: {spent}")


if __name__ == "__main__":
    main()
