"""Build test/love_joy_v80.md: the live v74 with section 4 sharpened around the owner's five tests, and no new thinking step.

Everything else is copied word for word. Usage: python test/build_v80.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v74_live.md").read_text(encoding="utf-8")
LINES = {
    "asking": "What question is this person living in? Say it in their own voice, in one short line. Hear the belief about love, worth or joy inside it.",
    "deeper": "What deeper question opens their eyes, so that this belief no longer holds? Ask it about the person or thing they complain of, not about their own concern or wish: who or what is really here, beyond the trouble, and what good does it hold today that they have not seen? When their strongest words are about themselves or their own life, ask it about that life. If its answer is something to do, something they wish for, praise for caring, a balance between two needs, or true of anyone, such as \"a whole person\", go deeper.",
    "hook": "Show the good they had not seen, inside the very thing that troubles them. It is the answer to the deeper question. Do not ask it; show it.",
    "expanded": "Say what the hook has not said. Begin with the joy that this new view opens. Name it fully and surely, as someone who knows it well, so that they feel it as they read. Then let the old belief fall away: show how the same situation looks without it, and never weigh it against another need. If someone else is involved, their care may be named as a possibility, without excusing hurtful behaviour.",
    "practise": "Give one act, at a natural moment, in which they live this love with the same person or thing and enjoy it, before anything is fixed. It is not a talk about the problem or a plan. Practical help or words to say can follow, in one short sentence.",
    "closing": "One strong line made from this person's own situation, so that it would make no sense on another person's card. Do not repeat the hook.",
}
for name, line in LINES.items():
    text, count = re.subn(rf"^- \*\*{name}:\*\* .*$", lambda m: f"- **{name}:** {line}", text, flags=re.M)
    assert count == 1, name

# The owner's own edit to the live prompt.
assert text.count("a 16-year-old knows") == 1
text = text.replace("a 16-year-old knows", "a 12-year-old knows")
(HERE / "love_joy_v80.md").write_text(text, encoding="utf-8")
