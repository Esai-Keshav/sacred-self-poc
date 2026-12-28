"""Two calls per card: today's prompt writes the draft, then a second call corrects it the way the client did.

Usage: uv run python test/correct.py LABEL QUESTION[,QUESTION] --model NAME [--runs 2]
Hook, expanded and closing change; in the practise, only arbitrary timings and small comforts do. Results go to test/runs/LABEL.json, never to Supabase.
"""

import argparse
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]

from pydantic import BaseModel, Field  # noqa: E402
from pydantic_ai import Agent, ModelRetry  # noqa: E402

import agent as app  # noqa: E402
import config  # noqa: E402
from try_prompt import HELD_OUT, MAX_CARDS, MAX_SPEND, QUESTIONS, RUNS, one_card, without_example  # noqa: E402

DRAFT = (HERE / "love_joy_v51.md").read_text(encoding="utf-8")
CORRECT = (HERE / "correct" / "correct.md").read_text(encoding="utf-8")
SAFETY = re.compile(
    r"safety first|safety comes first|suicid|self-harm|(hurt|harm)(ing)? yourself|not want(ing)? to (live|be alive)|emergency|crisis",
    re.I,
)
HOOK, CLOSING = config.hook_words("love_joy"), config.closing_words("love_joy")


class Change(BaseModel):
    """Words in the draft's practise, and what replaces them."""

    old: str
    new: str


class Corrected(BaseModel):
    """The corrected parts. The fields are explained in section 3 of the prompt."""

    missed: str
    meaning: str
    hook: str = Field(description=f"{HOOK[0]}-{HOOK[1]} words.")
    expanded: str = Field(description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words.")
    practise_changes: list[Change]
    closing: str = Field(description=f"Under {CLOSING[1] + 1} words, one sentence.")


def check(card: Corrected) -> Corrected:
    app.check_hook_length(card.hook, "love_joy")
    app.check_expanded(card.expanded, "love_joy")
    app.check_closing(card.closing, "love_joy")
    if len(card.expanded.split()) < 30:
        raise ModelRetry("expanded is too short. Write 35 to 50 words.")
    return card


def apply_changes(practise: str, changes: list[Change]) -> str:
    """The draft's practise with only the listed words replaced."""
    for change in changes:
        if not change.old or practise.count(change.old) != 1:
            raise ModelRetry(f'"{change.old}" is not in the practise exactly once. Copy the exact words into old.')
        practise = practise.replace(change.old, change.new)
    app.check_practise(practise, "love_joy")
    return practise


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
    """The corrected card. A draft about safety is returned as it is."""
    if SAFETY.search(" ".join(str(v) for v in draft.values())) or "practise" not in draft:
        return {"card": draft, "route": "draft kept for safety", "cost": 0}
    writer = Agent(model, output_type=Corrected, system_prompt=prompt, retries=8)
    writer.output_validator(check)

    @writer.output_validator
    def _check_practise(card: Corrected) -> Corrected:
        apply_changes(draft["practise"], card.practise_changes)
        return card

    parts = "\n".join(f"- {f}: {draft[f]}" for f in ("hook", "expanded", "practise", "closing"))
    result = writer.run_sync(
        f"The person's message:\n{question}\n\nThe draft:\n{parts}",
        model_settings={"max_tokens": 12000, "thinking": config.REASONING_EFFORT},
    )
    cost = 0 if not isinstance(model, str) else float(
        sum(m.cost().total_price for m in result.all_messages() if isinstance(m, app.ModelResponse))
    )
    card = result.output.model_dump()
    card["practise"] = apply_changes(draft["practise"], result.output.practise_changes)
    return {"card": card, "route": "corrected", "cost": cost, "retries": app.retry_reasons(result.all_messages())}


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
