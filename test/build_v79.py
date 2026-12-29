"""Build test/love_joy_v79.md: v78 with four edits in section 4, so the card reaches how the person sees their own life.

Everything else is copied word for word. Usage: python test/build_v79.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v78.md").read_text(encoding="utf-8")
SWAPS = {
    "Take the very thing that hurts most and look at it with love, in at least two of these ways.": "Start from their strongest words, above all any words about themselves or their whole life, and not from the smallest event. Look with love, in at least two of these ways.",
    "Who are they to someone, before any result or role?": "Who are they to someone, before any result or role? And what in their own life is alive or beginning now?",
    "If their message holds a second pain, let the same truth reach it.": "When their words speak of themselves or their life, the truth must change how they see that. If their message holds a second pain, let the same truth reach it.",
    "If your answer weighs two needs,": "If your answer only finds a small good thing that remains, weighs two needs,",
    "with the person in their story when there is one.": "with the person in their story, or in their own life when that is what their words are about. It never depends on someone else giving them more.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v79.md").write_text(text, encoding="utf-8")
