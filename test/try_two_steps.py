"""Runs the new two-step version on GPT-6.1 Terra: 4 answers in total.

1. Keep love_joy_find.md and love_joy_write.md in the same folder as this file.
2. Set your OPENAI_API_KEY as you do for the app.
3. Run: python try_two_steps.py
4. Send the file two_steps_results.md
"""

import asyncio
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent

load_dotenv()

MODEL = "openai:gpt-6.1-terra"
INPUT_PRICE, OUTPUT_PRICE = 1, 5  # US dollars per 1 million tokens
RUNS = {"Child": 2, "Sickness": 1, "Phone": 1}
SETTINGS = {"openai_reasoning_effort": "high"}
HERE = Path(__file__).parent

# None of these messages is in the prompt's examples, so the model cannot copy the client's answer.
MESSAGES = {
    "Child": (
        "give guide me here- my child is constantly seeking for my attention.. how much every time i spend it is not "
        "suffiecient.. in the end , i shout and then only he leaves.. he never understands when i tell softly"
    ),
    "Sickness": (
        "My discipline always is shaken by my sickness. When I pick the momentum, I suddenly fall sick and loose the "
        "practice for 2 weeks. after that it is again difficult to the rhythm"
    ),
    "Phone": (
        "I keep telling my husband to spend less time on his phone when he is at home. He never listens. Even the "
        "sight of him holding his phone makes me angry."
    ),
}


# Word limits: change these numbers if your app's config uses different ones.
class Card(BaseModel):
    hook: str = Field(description="20-35 words. The Hook.")
    expanded: str = Field(description="40-60 words. The Detailed Explanation.")
    practise: str = Field(description="Under 55 words. The Actionable Step.")
    closing: str = Field(
        description="Under 16 words. The Finishing Line, one sentence."
    )


class Found(BaseModel):
    belief: str = Field(
        description="The false belief in one line: 'Love means…', 'Worth means…' or 'Joy means…'."
    )
    beauty: str = Field(
        description="The one love or goodness already here, said to them as 'You'."
    )
    truth: str = Field(
        description="What is true instead of 'belief', in one plain sentence."
    )
    joy: str = Field(description="One joy they can live here, growing from 'truth'.")


async def ask(prompt, output_type, message):
    """Return the output and its approximate cost in dollars."""
    agent = Agent(
        MODEL,
        output_type=output_type,
        instructions=prompt,
        retries=1,
        model_settings=SETTINGS,
    )
    result = await agent.run(message)
    usage = result.usage() if callable(result.usage) else result.usage
    return result.output, (
        usage.input_tokens * INPUT_PRICE + usage.output_tokens * OUTPUT_PRICE
    ) / 1_000_000


def show(output) -> str:
    return "\n\n".join(f"{name}: {text}" for name, text in output.model_dump().items())


async def two_steps(message):
    find, write = (
        (HERE / name).read_text(encoding="utf-8")
        for name in ("love_joy_find.md", "love_joy_write.md")
    )
    found, cost_1 = await ask(find, Found, message)
    card, cost_2 = await ask(
        write,
        Card,
        f"{message}\n\n---\nFound in step 1:\nBelief: {found.belief}\nBeauty: {found.beauty}\nTruth: {found.truth}\n"
        f"Joy: {found.joy}",
    )
    return f"STEP 1\n\n{show(found)}\n\nSTEP 2\n\n{show(card)}", cost_1 + cost_2


async def run_safely(way, message):
    try:
        return await way(message)
    except Exception as error:
        return f"FAILED: {type(error).__name__}: {error}", 0


async def main() -> None:
    lines, total = [], 0
    for title, message in MESSAGES.items():
        lines.append(f"# {title}\n\nMessage: {message}")
        answers = await asyncio.gather(
            *(run_safely(two_steps, message) for _ in range(RUNS[title]))
        )
        for number, (answer, cost) in enumerate(answers, 1):
            total += cost
            lines.append(f"## {title}, run {number} (about ${cost:.4f})\n\n{answer}")
        print(f"done: {title}. Spent so far: about ${total:.3f}")
    (HERE / "two_steps_results.md").write_text("\n\n".join(lines), encoding="utf-8")
    print("Saved two_steps_results.md")


if __name__ == "__main__":
    asyncio.run(main())
