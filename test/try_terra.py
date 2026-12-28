"""Runs two new ways on GPT-6.1 Terra: 6 answers in total.

1. Keep love_joy_v43.md, love_joy_find.md and love_joy_write.md in the same folder as this file.
2. Set your OPENAI_API_KEY as you do for the app.
3. Run: python try_terra.py
4. Send the file terra_results.md
"""

import asyncio
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent

load_dotenv()
MODEL = "openai:gpt-6.1-terra"
INPUT_PRICE, OUTPUT_PRICE = 1, 5  # US dollars per 1 million tokens
RUNS = {"Child": 2, "Sickness": 1}
SETTINGS = {"openai_reasoning_effort": "high"}
HERE = Path(__file__).parent

# Neither message is in the prompt's examples, so the model cannot copy the client's answer.
MESSAGES = {
    "Child": (
        "give guide me here- my child is constantly seeking for my attention.. how much every time i spend it is not "
        "suffiecient.. in the end , i shout and then only he leaves.. he never understands when i tell softly"
    ),
    "Sickness": (
        "My discipline always is shaken by my sickness. When I pick the momentum, I suddenly fall sick and loose the "
        "practice for 2 weeks. after that it is again difficult to the rhythm"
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
    insights: list[str] = Field(
        min_length=1,
        max_length=3,
        description="What is true instead of 'belief', once for each of three different principles.",
    )
    insight: str = Field(description="The one of the three that opens the heart most.")


# Way 1 sends the message inside this text, so the model does not answer it as a request for a plan.
WRAPPER = (
    "A person shared this:\n\n{message}\n\n"
    "Write their Love & Joy card. Even if they ask how to manage the problem, first show them what is beautiful "
    "here and what love truly is. If they are in danger, follow the safety section instead."
)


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


async def own_job(message):
    prompt = (HERE / "love_joy_v43.md").read_text(encoding="utf-8")
    card, cost = await ask(prompt, Card, WRAPPER.format(message=message))
    return show(card), cost


async def two_steps(message):
    find, write = (
        (HERE / name).read_text(encoding="utf-8")
        for name in ("love_joy_find.md", "love_joy_write.md")
    )
    found, cost_1 = await ask(find, Found, message)
    card, cost_2 = await ask(
        write,
        Card,
        f"{message}\n\n---\nFound in step 1:\nBelief: {found.belief}\nBeauty: {found.beauty}\nInsight: {found.insight}",
    )
    return f"STEP 1\n\n{show(found)}\n\nSTEP 2\n\n{show(card)}", cost_1 + cost_2


async def run_safely(way, message):
    try:
        return await way(message)
    except Exception as error:
        return f"FAILED: {type(error).__name__}: {error}", 0


async def main() -> None:
    ways = {"Way 1, version 43": own_job, "Way 2, two steps": two_steps}
    lines, total = [], 0
    for title, message in MESSAGES.items():
        lines.append(f"# {title}\n\nMessage: {message}")
        for name, way in ways.items():
            answers = await asyncio.gather(
                *(run_safely(way, message) for _ in range(RUNS[title]))
            )
            for number, (answer, cost) in enumerate(answers, 1):
                total += cost
                lines.append(
                    f"## {title}: {name}, run {number} (about ${cost:.4f})\n\n{answer}"
                )
            print(f"done: {title}, {name}. Spent so far: about ${total:.3f}")
    (HERE / "terra_results.md").write_text("\n\n".join(lines), encoding="utf-8")
    print("Saved terra_results.md")


if __name__ == "__main__":
    asyncio.run(main())
