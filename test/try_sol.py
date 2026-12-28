"""Runs two messages on GPT-6.2 Sol with two prompts, twice each: 8 answers in total.

1. Keep love_joy_v42.md in the same folder as this file.
2. Set your OPENAI_API_KEY as you do for the app.
3. Run: python try_sol.py
4. Send the file sol_results.md
"""

import asyncio
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent

load_dotenv()

MODEL = "openai:gpt-6.2-sol"
INPUT_PRICE, OUTPUT_PRICE = 2, 10  # US dollars per 1 million tokens
RUNS = 2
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


async def ask(prompt, output_type, message) -> tuple[str, float]:
    """Return the answer and its approximate cost in dollars."""
    agent = Agent(
        MODEL,
        output_type=output_type,
        instructions=prompt,
        retries=1,
        model_settings=SETTINGS,
    )
    try:
        result = await agent.run(message)
    except Exception as error:
        return f"FAILED: {type(error).__name__}: {error}", 0
    usage = result.usage() if callable(result.usage) else result.usage
    cost = (
        usage.input_tokens * INPUT_PRICE + usage.output_tokens * OUTPUT_PRICE
    ) / 1_000_000
    if isinstance(result.output, str):
        return result.output, cost
    return "\n\n".join(
        f"{name}: {text}" for name, text in result.output.model_dump().items()
    ), cost


async def main() -> None:
    setups = {
        "Version 42": ((HERE / "love_joy_v42.md").read_text(encoding="utf-8"), Card),
        "Simple prompt": (SIMPLE_PROMPT, str),
    }
    lines, total = [], 0
    for title, message in MESSAGES.items():
        lines.append(f"# {title}\n\nMessage: {message}")
        for name, setup in setups.items():
            answers = await asyncio.gather(*(ask(*setup, message) for _ in range(RUNS)))
            for number, (answer, cost) in enumerate(answers, 1):
                total += cost
                lines.append(
                    f"## {title}: Sol, {name}, run {number} (about ${cost:.4f})\n\n{answer}"
                )
            print(f"done: {title}, {name}. Spent so far: about ${total:.3f}")
    (HERE / "sol_results.md").write_text("\n\n".join(lines), encoding="utf-8")
    print("Saved sol_results.md")


if __name__ == "__main__":
    asyncio.run(main())
