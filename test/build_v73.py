"""Build test/love_joy_v73.md: v72 with the deeper question tied to the very thing the person complains of, and the joy named fully again.

Everything else is copied word for word. Usage: python test/build_v73.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v72.md").read_text(encoding="utf-8")
SWAPS = {
    "It is about who they are, who the other person is, or what this life already holds, and its answer is already true today. If its answer is something to do, go deeper.": "Ask it about the very thing they complain of: what good does that thing hold, come from or make possible, already true today? If its answer is something to do, or something they wish for instead, go deeper into the thing itself.",
    "Let them feel the joy that this new view opens, and name what has been hiding it.": "Begin with the joy that this new view opens. Name it fully and surely, as someone who knows it well, so that they feel it as they read. Then name what has been hiding it.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v73.md").write_text(text, encoding="utf-8")
