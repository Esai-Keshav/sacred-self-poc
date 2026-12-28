import re
from datetime import datetime
from pathlib import Path

import config

PROMPT_DIR = Path(__file__).parent / "prompt"

# Each perspective is one complete prompt file. prompt/dump/ holds old prompts and is never loaded,
# except love_joy_correct.md when config.CORRECT_LOVE_JOY is True.
PROMPT_FILES = {
    "willingness": "willingness_reason.md",
    "love_joy": "love_joy.md",
}
PERSPECTIVE = "willingness"

CRISIS_SECTION = re.compile(r"<!-- crisis -->\n(.*?)<!-- /crisis -->\n+", re.DOTALL)


def _fill(text: str, perspective: str | None = None) -> str:
    """Put the card length limits from config into the Markdown guide."""
    practise_min, practise_max = config.practise_words(perspective)
    closing_min, closing_max = config.closing_words(perspective)
    values = {
        "{HOOK_MIN}": config.HOOK_MIN_WORDS,
        "{HOOK_MAX}": config.HOOK_MAX_WORDS,
        "{EXP_MIN}": config.EXPANDED_MIN_WORDS,
        "{EXP_MAX}": config.EXPANDED_MAX_WORDS,
        "{PRACTISE_MIN}": practise_min,
        "{PRACTISE_MAX}": practise_max,
        "{CLOSING_MIN}": closing_min,
        "{CLOSING_MAX}": closing_max,
    }
    for placeholder, value in values.items():
        text = text.replace(placeholder, str(value))
    return text


def today_line(now: datetime) -> str:
    """e.g. 'Today is Friday, 20 November 2026.' Added per request so the date is current."""
    return f"Today is {now:%A}, {now.day} {now:%B %Y}."


def build_system_prompt(perspective: str = PERSPECTIVE) -> str:
    """The perspective's file. Love & Joy is the client's text, unchanged. Willingness + Reason
    gets its word limits from config, and its crisis section only when config.CRISIS_RULES is True."""
    text = (PROMPT_DIR / PROMPT_FILES[perspective]).read_text(encoding="utf-8")
    if perspective == "love_joy":
        return text
    text = CRISIS_SECTION.sub(r"\1\n" if config.CRISIS_RULES else "", text)
    return _fill(text, perspective)
