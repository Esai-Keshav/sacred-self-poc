"""Build test/love_joy_v78.md: the live v77 without the map of situations. A way of looking replaces it.

The client's cards are copied word for word; each example gains one `look` line in its thinking.
Usage: python test/build_v78.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v77_live.md").read_text(encoding="utf-8")

THINK = """## Think first

- **now:** What do they believe about love, worth or joy that makes this hurt? Say it in their own voice, in one short line. Look at their strongest words.
- **look:** Take the very thing that hurts most and look at it with love, in at least two of these ways. Write what each one shows in this person's own facts:
  - *From the other side:* What may this moment be for the other person in it?
  - *Inside the thing itself:* What love, care or effort is it made of, and whose day does it reach?
  - *What is coming to them:* What are they being given here that the pain hides?
  - *Who they are here:* Who are they to someone, before any result or role?
- **truth:** Of what you saw, choose what turns the belief around and what this person would least expect. Say it in one plain sentence, and add no facts. If their message holds a second pain, let the same truth reach it. If your answer weighs two needs, says that they still matter, praises their wish, gives advice, or rests their worth on what they learned, did or achieved, look again.

"""
text, n = re.subn(r"## Think first\n.*?(?=## Then write one natural talk)", lambda _: THINK, text, flags=re.S)
assert n == 1

OLD = " The `place` line is left out, because these situations came before the map."
assert text.count(OLD) == 1
text = text.replace(OLD, "")

# One line per example, in order: what two of the ways of looking show.
LOOKS = [
    "Inside the thing itself, the fear is made of love for my family. Who I am here: the one they love, whatever my job is.",
    "Inside the thing itself, the worry is love wanting to protect. What is coming to me: this day with them, and the strength they have too.",
    "From the other side, they may be afraid and want to be recognised. Who I am here: someone whose goodness does not come from them.",
    "From the other side, the mother may want the child to grow, the father may want gentleness, and the child wants the mother respected. Inside the thing itself, each raised voice is made of care.",
    "From the other side, a family may be waiting for this home. Inside the thing itself, the noise is made of work that feeds someone and a dream taking shape.",
    "From the other side, this may be the sound someone has waited years to hear. What is coming to me: a share in their happiness.",
    "From the other side, each of them may be struggling to be understood. What is coming to me: the good moments I have with each one.",
    "From the other side, my parents' questions may be their way of being close to me. What is coming to me: a new chance and a visit from people who love me, on one day.",
    "What is coming to me: a living today, and time to explore. Inside the thing itself, not knowing is made of parts of me I have yet to meet.",
    "Inside the thing itself, these exams are my dream of teaching taking shape. From the other side, my husband does offer to help, and may be glad to share this milestone.",
    "From the other side, each of them may care about different things, or be afraid. Who I am here: the one who can help them find what they love.",
    "From the other side, my grandparents go because they love, with no invitation needed. What is coming to me: that same love, in my own family.",
    "From the other side, the men at home may be glad to do this for me. What is coming to me: love, in the shape of help.",
    "From the other side, he may need someone who sees him and not his losses. Who I am here: his brother or sister, before any profit.",
    "Inside the thing itself, the pain comes from a body that has worked beside me every day. What is coming to me: its company, all my life.",
    "From the other side, my parents may be worried about my future. Inside the thing itself, all this study is made of things I now understand and could not before.",
]
parts = re.split(r"(?m)^(?=- truth: )", text)
assert len(parts) == len(LOOKS) + 1
text = parts[0] + "".join(f"- look: {look}\n{part}" for look, part in zip(LOOKS, parts[1:]))
(HERE / "love_joy_v78.md").write_text(text, encoding="utf-8")
