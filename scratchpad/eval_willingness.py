"""Grade willingness cards on a fixed 10-thought set, before and after a prompt change.

Usage: uv run python scratchpad/eval_willingness.py before|after

Generates one card per thought with agent._run, grades it with the rubric in
scripts/grade.py (before -> after, lift = after >= willingness), and writes
scratchpad/eval_<tag>.json. Nothing is saved to Supabase.

The thoughts are chosen so that none of them appears in prompt/ or the EXAMPLES
lists: the model cannot copy a card it has already been shown.
"""

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import agent  # noqa: E402
import grade as grade_mod  # noqa: E402

THOUGHTS = [
    # comparison
    "My friend got into a better college than me and now everyone congratulates her. I feel small.",
    # rejection, persistence
    "I have applied to 40 companies and heard nothing back. I am starting to lose hope.",
    # repeated quitting
    "I keep promising my parents I will study daily, but I break it every week.",
    # conflict after losing my temper
    "My younger brother took my car without asking and I exploded at him. Now he won't speak to me.",
    # criticism / career setback
    "I was passed over for team lead again. My manager says I am not ready.",
    # loss of motivation
    "I cancelled my music classes after three months and haven't touched the instrument since.",
    # financial difficulty
    "My tuition centre lost half its students after a rival opened nearby.",
    # personal mistake
    "I said something cruel to my best friend in anger and she has not called since.",
    # comparison at work
    "Everyone in my office batch is already a senior engineer. I am still in the same role.",
    # apathy / uncertainty
    "I am 27 and still don't know what I want to do with my life. I feel stuck.",
]


def run_one(thought: str) -> dict:
    try:
        _text, result, _cost = agent._run(thought, "willingness")
    except Exception as error:  # noqa: BLE001 - a failed card counts as not lifted
        return {"thought": thought, "error": f"{type(error).__name__}: {error}"}
    card = result.output
    if not isinstance(card, agent.Card):
        return {"thought": thought, "error": "FALLBACK (not a personal issue)"}
    record = {"thought": thought, **card.model_dump()}
    graded = grade_mod.grade(record)
    record["grade"] = graded.model_dump()
    record["lifted"] = grade_mod.lifted(graded.before, graded.after)
    return record


def main(tag: str) -> None:
    started = time.time()
    records = []
    for number, thought in enumerate(THOUGHTS, start=1):
        record = run_one(thought)
        records.append(record)
        if "error" in record:
            print(f"[{number}/10] ERROR {record['error']}")
            continue
        grade = record["grade"]
        mark = "lifted" if record["lifted"] else "NOT lifted"
        print(
            f"[{number}/10] {grade['before']} -> {grade['after']} {mark} | "
            f"hook {grade['hook']} expanded {grade['expanded']} practise {grade['practise']}"
        )
        print(f'   weakest: "{grade["weakest_line"]}"')
        print(f'   why: {grade["why"]}')

    out = Path(__file__).parent / f"eval_{tag}.json"
    out.write_text(json.dumps(records, indent=2), encoding="utf-8")
    lifted = sum(1 for r in records if r.get("lifted"))
    errors = sum(1 for r in records if "error" in r)
    print(f"\nLifted {lifted}/{len(records)} ({errors} errors) in {time.time() - started:.0f}s")
    print(f"Written to {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "before")
