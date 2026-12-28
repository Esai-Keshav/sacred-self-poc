"""Build test/love_joy_v66.md: v64 with two instructions, turn the painful fact around and say what the joy feels like.

Everything else is copied word for word. Usage: python test/build_v66.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v64.md").read_text(encoding="utf-8")
SWAPS = {
    "- **hook:** Turn their eyes from the trouble to what is already there to celebrate.": "- **hook:** Turn the painful fact itself around. Take the very thing that troubles them and show its other side, the side there is to celebrate. Do not place something nice beside the pain. For example, the help that makes someone feel guilty is love being given to them.",
    "- **expanded:** Open up the joy within the experience, so that they relate to it in a new way.": "- **expanded:** Begin with the joy within the experience, and say what it feels like, so that they can feel it as they read. Do not only call it good or worth appreciating. Not \"Your garden is worth appreciating\", but \"There is such joy in finding the first green leaf on something you planted\".",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v66.md").write_text(text, encoding="utf-8")
