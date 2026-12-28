"""Build test/love_joy_v67.md: v66 without the line that allows naming the hurt, and a practise that invites instead of complaining.

Everything else is copied word for word. Usage: python test/build_v67.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v66.md").read_text(encoding="utf-8")
SWAPS = {
    "You may say once that the behaviour hurts, and mention a trusted adult once, at the end of practise.": "The person already knows that it hurts, so do not tell them again, and never excuse the behaviour. A trusted adult may be mentioned once, at the end of practise.",
    "A warm word to someone, or practical help, can follow.": "Practical help can follow. If they speak to the other person, let them warmly share what would help them, not complain about what is wrong.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v67.md").write_text(text, encoding="utf-8")
