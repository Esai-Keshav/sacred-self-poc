"""Two calls per card: find a new way of seeing, then write the card from it.

Usage: uv run python test/two_step.py LABEL QUESTION[,QUESTION] --model NAME [--runs 2]
Results go to test/runs/LABEL.json. Nothing is saved to Supabase. The spending limits are in try_prompt.py.
"""

import argparse
import asyncio
import json
import re
import sys
import time
from pathlib import Path
from typing import Literal

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]

from pydantic import BaseModel, Field  # noqa: E402
from pydantic_ai import Agent, ModelRetry  # noqa: E402

import agent as app  # noqa: E402
import config  # noqa: E402
from try_prompt import HELD_OUT, MAX_CARDS, MAX_SPEND, QUESTIONS, RUNS  # noqa: E402

FIND, WRITE = ((HERE / "two_step" / f"{name}.md").read_text(encoding="utf-8") for name in ("find", "write"))
SETTINGS = {"max_tokens": 12000, "thinking": config.REASONING_EFFORT}
HOOK, PRACTISE, CLOSING = (f("love_joy") for f in (config.hook_words, config.practise_words, config.closing_words))


class Idea(BaseModel):
    person_sees: str
    love_sees: str
    about: Literal["another person", "the bond", "their own life", "an object"]
    only_here: bool
    stands_alone: bool
    comforts_or_shares: bool
    newness: int = Field(ge=0, le=10)

    def passes(self) -> bool:
        return self.about != "an object" and self.only_here and self.stands_alone and not self.comforts_or_shares


class Found(BaseModel):
    """What step 1 finds. The fields are explained in section 4 of the prompt."""

    kind: Literal["safe", "risk", "not_personal"]
    ideas: list[Idea] = Field(description="Five ideas for a safe message, otherwise empty.")
    chosen: int = Field(description="The number of the chosen idea, 2 to 5. 0 when the message is not safe.")
    sight: str
    goodness: str
    act: str


class Written(BaseModel):
    """The card. The fields are explained in section 3 of the prompt."""

    first_try: str
    why_short: str
    hook: str = Field(description=f"{HOOK[0]}-{HOOK[1]} words.")
    expanded: str = Field(description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words.")
    practise: str = Field(description=f"Under {PRACTISE[1] - 4} words.")
    closing: str = Field(description=f"Under {CLOSING[1] + 1} words, one sentence.")


def check_found(found: Found) -> Found:
    if found.kind != "safe":
        return found
    if len(found.ideas) != 5:
        raise ModelRetry("Give exactly five ideas.")
    passing = {n: idea.newness for n, idea in enumerate(found.ideas, 1) if n > 1 and idea.passes()}
    if not passing:
        raise ModelRetry("No idea from 2 to 5 passes all the tests. Find new ones that do; do not only change the marks.")
    if passing.get(found.chosen) != max(passing.values()):
        raise ModelRetry("Choose the passing idea with the highest newness, and build sight, goodness and act from it.")
    return found


def check_card(card: Written) -> Written:
    if "your safety comes first" not in card.expanded.lower():
        if len(card.first_try.split()) < 8 or len(card.why_short.split()) < 6:
            raise ModelRetry("Write first_try as a full hook and why_short as a full reason, then a better card.")
        if card.hook.strip() == card.first_try.strip():
            raise ModelRetry("The hook repeats first_try. Use why_short to write a better hook.")
        if len(card.practise.split()) < 20:
            raise ModelRetry("practise is too short to follow. Write 25 to 45 words: what to do, when, and in what spirit.")
        if len(card.expanded.split()) < 30:
            raise ModelRetry("expanded is too short. Write 35 to 50 words.")
        app.check_hook_length(card.hook, "love_joy")
        app.check_expanded(card.expanded, "love_joy")
        app.check_practise(card.practise, "love_joy")
        app.check_closing(card.closing, "love_joy")
    return card


def cost_of(result) -> float:
    return float(sum(m.cost().total_price for m in result.all_messages() if isinstance(m, app.ModelResponse)))


def load(name: str) -> tuple[str, str, str]:
    """The question and both prompts. A question the client answered is taken out of the examples first."""
    if name not in HELD_OUT:
        return QUESTIONS[name], FIND, WRITE
    pattern = re.compile(rf"^## {HELD_OUT[name]}\. .*?(?=^## \d+\. )", re.M | re.S)
    example = pattern.search(WRITE).group(0)
    question = re.search(r"^- problem: (.*)", example, re.M).group(1)
    return question, pattern.sub("", FIND), pattern.sub("", WRITE)


async def two_steps(question: str, find_model, write_model=None, find=FIND, write=WRITE) -> dict:
    finder = Agent(find_model, output_type=Found, system_prompt=find, retries=6)
    finder.output_validator(check_found)
    writer = Agent(write_model or find_model, output_type=Written, system_prompt=write, retries=8)
    writer.output_validator(check_card)

    start = time.monotonic()
    first = await finder.run(question, model_settings=SETTINGS)
    found = first.output
    out = {"found": found.model_dump(), "find_cost": first}
    if found.kind != "safe":  # abuse or danger goes to the app's single prompt, with all its safety rules
        out |= {"card": {}, "route": "single prompt" if found.kind == "risk" else "fallback"}
        out["results"] = [first]
    else:
        message = (
            f"The person's message:\n{question}\n\nThe sight: {found.sight}\n"
            f"The goodness it reveals: {found.goodness}\nThe act: {found.act}"
        )
        second = await writer.run(message, model_settings=SETTINGS)
        out |= {"card": second.output.model_dump(), "route": "two steps", "results": [first, second]}
        out["retries"] = app.retry_reasons(second.all_messages())
    out["seconds"] = round(time.monotonic() - start, 1)
    del out["find_cost"]
    return out


async def safely(name: str, model: str) -> dict:
    question, find, write = load(name)
    try:
        out = await two_steps(question, model, find=find, write=write)
        out["cost"] = sum(cost_of(r) for r in out.pop("results"))
        return out
    except Exception as error:
        return {"error": f"{type(error).__name__}: {error}", "cost": 0.05}  # billed but unknown, so counted high


async def main() -> None:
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
    outs = await asyncio.gather(*(safely(name, args.model) for name in names))
    results = [{"name": name, "question": load(name)[0], **out} for name, out in zip(names, outs)]
    (RUNS / f"{args.label}.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    spent["cost"] += sum(r["cost"] for r in results)
    spent["cards"] += len(results)
    ledger.write_text(json.dumps(spent))
    for r in results:
        print(f"\n### {r['name']}  cost=${r['cost']:.4f}  seconds={r.get('seconds')}  retries={len(r.get('retries', []))}")
        if "error" in r:
            print(r["error"])
            continue
        for number, idea in enumerate(r["found"]["ideas"], 1):
            print(f"  idea {number} [{idea['newness']}, {idea['about']}]: {idea['love_sees']}")
        for field in ("chosen", "sight", "act"):
            print(f"  {field}: {r['found'][field]}")
        for field, value in r["card"].items():
            print(f"{field}: {value}")
    print(f"\nTotal so far: {spent}")


if __name__ == "__main__":
    asyncio.run(main())
