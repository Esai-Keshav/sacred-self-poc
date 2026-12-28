"""Runs one message through six setups, three times each, to find what causes the balanced answers.

1. Keep love_joy_v41.md and love_joy_v42.md in the same folder as this file.
2. Set your OPENAI_API_KEY as you do for the app.
3. Run: python find_cause.py
4. Send the file results.md
"""

import asyncio
import re
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent
from pydantic_ai.messages import ModelRequest, ModelResponse, TextPart, UserPromptPart

MODEL = "openai:gpt-6.1-terra"
RUNS = 3
SETTINGS = {"openai_reasoning_effort": "high"}
HERE = Path(__file__).parent

load_dotenv()
MESSAGE = (
    "give guide me here- my child is constantly seeking for my attention.. how much every time i spend it is not "
    "suffiecient.. in the end , i shout and then only he leaves.. he never understands when i tell softly"
)

# Replace this with your client's own simple prompt when you have it.
SIMPLE_PROMPT = (
    "You are a loving and joyful spiritual coach. Help this person see the beauty and love hidden inside their "
    "difficulty, so that the situation means something new to them. Use simple words. Answer in four short parts: "
    "hook, detailed explanation, actionable step, finishing line."
)


# Word limits: change these numbers if your app's config uses different ones.
class Card(BaseModel):
    hook: str = Field(description="20-35 words. The Hook.")
    expanded: str = Field(description="40-60 words. The Detailed Explanation.")
    practise: str = Field(description="Under 55 words. The Actionable Step.")
    closing: str = Field(
        description="Under 16 words. The Finishing Line, one sentence."
    )


class TalkFirstCard(BaseModel):
    full_talk: str = Field(
        description="The whole answer as one natural talk to the person, without headings."
    )
    hook: str = Field(
        description="20-35 words. The Hook, taken from full_talk in the same words where possible."
    )
    expanded: str = Field(
        description="40-60 words. The Detailed Explanation, taken from full_talk in the same way."
    )
    practise: str = Field(
        description="Under 55 words. The Actionable Step, taken from full_talk in the same way."
    )
    closing: str = Field(
        description="Under 16 words. The Finishing Line, taken from full_talk in the same way."
    )


def example_turns(examples: str) -> list:
    """Turn the examples into earlier chat turns: the person's message, then the coach's answer."""
    turns = []
    for block in re.split(r"^## \d+\. ", examples, flags=re.M)[1:]:
        parts = dict(
            re.findall(
                r"^- (Problem statement|hook|expanded|practise|closing): (.+)$",
                block,
                flags=re.M,
            )
        )
        problem = parts.pop("Problem statement")
        answer = "\n\n".join(f"{name}: {text}" for name, text in parts.items())
        turns.append(ModelRequest(parts=[UserPromptPart(content=problem)]))
        turns.append(ModelResponse(parts=[TextPart(content=answer)]))
    return turns


def build_setups() -> dict:
    prompt = (HERE / "love_joy_v41.md").read_text(encoding="utf-8")
    safety, output, examples = (
        prompt.index(h) for h in ("# 5. Essential", "# 6. Output", "# 7. Training")
    )
    parts_line = "\n\nWrite the answer as four labelled parts: hook, expanded, practise, closing."
    return {
        "A. Simple prompt, free text": (SIMPLE_PROMPT, str, []),
        "B. Version 41 as it is now": (prompt, Card, []),
        # For this test only. Never use a prompt without the safety section for real users.
        "C. Version 41 without the safety section": (
            prompt[:safety] + prompt[output:],
            Card,
            [],
        ),
        "D. Version 41, full talk first": (prompt, TalkFirstCard, []),
        "E. Version 41, examples as earlier chat turns": (
            prompt[:examples] + parts_line,
            str,
            example_turns(prompt[examples:]),
        ),
        "F. Version 42, shows how to find the new meaning": (
            (HERE / "love_joy_v42.md").read_text(encoding="utf-8"),
            Card,
            [],
        ),
    }


async def run_one(model, prompt, output_type, history) -> str:
    agent = Agent(
        model,
        output_type=output_type,
        instructions=prompt,
        retries=2,
        model_settings=SETTINGS,
    )
    try:
        result = await agent.run(MESSAGE, message_history=history)
    except Exception as error:
        return f"FAILED: {type(error).__name__}: {error}"
    if isinstance(result.output, str):
        return result.output
    return "\n\n".join(
        f"{name}: {text}" for name, text in result.output.model_dump().items()
    )


async def main(model=MODEL) -> None:
    lines = [f"Message: {MESSAGE}"]
    for name, setup in build_setups().items():
        answers = await asyncio.gather(*(run_one(model, *setup) for _ in range(RUNS)))
        for number, answer in enumerate(answers, 1):
            lines.append(f"## {name}, run {number}\n\n{answer}")
        print("done:", name)
    (HERE / "results.md").write_text("\n\n".join(lines), encoding="utf-8")
    print("Saved results.md")


if __name__ == "__main__":
    asyncio.run(main())
