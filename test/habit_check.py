"""Send a Love & Joy card back once when it has one of Terra's stock habits. Test only. Used by try_prompt.py --habits."""

import re

from pydantic_ai import ModelRetry

HABITS = {
    "The joy is unsure": (
        r"\bthere (?:can|could|may|might) be\b|\bcan (?:still )?(?:bring|hold|offer) (?:a |some )?(?:joy|warmth|comfort|satisfaction|pleasure)",
        "Say the joy as true and name it fully.",
    ),
    "It repeats the pain": (
        r"\bhurt(?:s|ful)?\b|\bpainful\b|\bhard to\b|\bdifficult to\b|\bit makes sense that\b",
        "Begin from what is good in the same fact.",
    ),
    "It reassures": (
        r"\beras(?:e|es|ed)\b|\btake(?:s|n)? away\b|\bmatters? (?:just as much|too)\b|\bnot measured\b|\bdo(?:es)?(?: not|n[’']t) (?:define|decide|diminish|mean)\b|\bdo(?: not|n[’']t) have to\b|\bneed not\b",
        "Say what is there to see.",
    ),
    "It balances two sides": (
        r"\bboth\b[^.]*\b(?:room|space|matter|belong)|\b(?:make|making|room) (?:room )?for both\b|\bneither\b",
        "Give one new view.",
    ),
}


def find_habits(card) -> list[str]:
    """One line per habit found in the parts the person reads."""
    text = " ".join((card.hook, card.expanded, card.closing))
    found = []
    for name, (pattern, advice) in HABITS.items():
        match = re.search(pattern, text, re.I)
        if match:
            found.append(f'{name} ("{match.group(0)}"). {advice}')
    return found


def add_habit_check(app, drafts: list) -> None:
    """Runs after the app's own word limits. Safety cards are skipped, and a card is sent back only once."""

    @app.get_agent("love_joy").output_validator
    def _habits(output):
        if not isinstance(output, app.LoveJoyCard) or app.is_safety_draft(output) or drafts:
            return output
        found = find_habits(output)
        if found:
            drafts.append({"card": {n: getattr(output, n) for n in type(output).model_fields}, "reasons": found})
            raise ModelRetry(
                " ".join(found) + " Do not swap in a similar phrase: look at the person's situation again and rewrite the whole card."
            )
        return output
