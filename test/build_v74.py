"""Build test/love_joy_v74.md: v73 with four edits in section 4, so the card changes how the person sees, not only what they do.

Everything else is copied word for word. Usage: python test/build_v74.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v73.md").read_text(encoding="utf-8")
SWAPS = {
    "Help them discover it again within the experience itself, and celebrate it.": "Help them discover it again within the experience itself, and celebrate it. The person should come away seeing their situation differently, not only behaving differently within the same view.",
    "Ask it about the very thing they complain of: what good does that thing hold, come from or make possible, already true today? If its answer is something to do, or something they wish for instead, go deeper into the thing itself.": "Ask it about the person or thing they complain of, not about their own concern or wish: who or what is really here, beyond the trouble, and what good does it hold today? If its answer is something to do, something they wish for, or praise for caring, go deeper.",
    "Then name what has been hiding it.": "Then name what has been hiding it, and show what becomes possible when they see this way.",
    "Let them live from the deeper question the next time they are in the same experience.": "Let the first step be living this new view: meeting the same person or thing as they now see it, before anything is fixed.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v74.md").write_text(text, encoding="utf-8")
