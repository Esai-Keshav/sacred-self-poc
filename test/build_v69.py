"""Build test/love_joy_v69.md: v68 with one line, look at what the person is living now. Usage: python test/build_v69.py"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v68.md").read_text(encoding="utf-8")
old = "Name it without the trouble.\n"
assert text.count(old) == 1
text = text.replace(old, "Name it without the trouble. Look at what they are living now, not at what they wish for.\n")
(HERE / "love_joy_v69.md").write_text(text, encoding="utf-8")
