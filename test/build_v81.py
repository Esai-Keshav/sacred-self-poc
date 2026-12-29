"""Build test/love_joy_v81.md: v74 with the owner's 12-year-old wording, and the rules changed to fit the client's example cards.

The cards win over the rules. Everything else is copied word for word. Usage: python test/build_v81.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v74.md").read_text(encoding="utf-8")
SWAPS = {
    "something they wish for, or praise for caring, go deeper.": "something they wish for, or only praise for caring, go deeper.",
    "Let the first step be living this new view: meeting the same person or thing as they now see it, before anything is fixed.": "Let them live this new view, meeting the same person or thing as they now see it. A warm or honest conversation, a plan, a practical step or a limit may come first or follow, as the situation needs. Two or three small linked steps are fine; a list of unrelated tasks is not.",
    "To say what is not lost, or what does not define them, is reassurance. Say what is there to see.": "To say what is not lost, or what does not define them, may open the way, but it is never the truth itself. Say what is there to see.",
    'Say the joy as true, without "can be" or "if you can".': 'Say the joy with confidence. "Can" and "might" may open a new view; never say "if you can".',
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)
(HERE / "love_joy_v81.md").write_text(text, encoding="utf-8")
