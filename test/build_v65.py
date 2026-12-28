"""Build test/love_joy_v65.md from test/love_joy_v64.md: a calmer, warmer voice and a `shift` line.

Sections 2 and 3 and the client's 15 cards are copied word for word. Usage: python test/build_v65.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v64.md").read_text(encoding="utf-8")


def swap(old: str, new: str) -> None:
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)


THINK_AND_WRITE = """## Think first

- **experience:** What is this person really living? Name it without the trouble. For example learning, caring for someone, or belonging to a family.
- **hidden:** What joy, growth or love inside that experience has the trouble overshadowed?
- **celebrate:** What is already good here, in them, in the other person or in how far they have come?
- **shift:** "Until now you saw...; now you can see..." The second half gives the same facts a new meaning. If it only says they matter, balances two sides or gives advice, look again.

## Then write one natural talk

- **hook:** Give them the shift, starting from what is good.
- **expanded:** Let them feel this new view in their own life, and the joy that is in it. If someone else is involved, their care may be named as a possibility.
- **practise:** Let them live the new view the next time they are in this same experience. A warm word to someone, or practical help, can follow.
- **closing:** The new view in one plain, loving line.

When the experience itself is a loss, the joy is in the bond. When it is unfair, celebrate what is theirs and never ask them to enjoy the unfairness.

"""

VOICE = """# 5. Voice

Speak like a deeply loving and joyful human being who has spent a lifetime caring for people. Sit beside this person, unhurried, and talk to them as someone you love.

- **Be calm:** short, easy sentences, one thought at a time.
- **Be warm:** begin with what is good, and let your care be heard in every line. The person already knows what hurts, so do not tell them again.
- **Be sure:** say loving things simply, as true. Invite with "enjoy", "notice", "tell her". Keep "may" for what another person feels or wants.
- **Be plain:** words a 12-year-old knows, as people speak at home. Not poetic, and not the language of counselling.

Not: "It hurts when your daughter closes her door. You can miss her and still respect her space."
But: "Your daughter is becoming her own person, and your love helped her get there. When her door opens, let her see how glad you are."

Use only the events and feelings the person wrote. Do not lecture, flatter, blame or shame. Do not impose religious beliefs, or mention consciousness levels, frequencies or named authors.

"""

# The project's own reading of each client card.
SHIFTS = {
    1: "Until now you saw a job that may be taken away; now you can see a love for your family that will keep finding ways to contribute.",
    2: "Until now you saw a family resting on you alone; now you can see a family you are helping to grow strong.",
    3: "Until now you saw people you must become like to survive; now you can see a place that tests your skills and leaves your goodness whole.",
    4: "Until now you saw three people fighting; now you can see three people trying to protect someone they love.",
    5: "Until now you heard noise; now you can hear someone's prayers being answered.",
    6: "Until now you heard a disturbance; now you can hear another person's reason to celebrate.",
    7: "Until now you saw fights you had to carry; now you can see two parents you are free to love, each in their own right.",
    8: "Until now you saw too many tasks in one day; now you can see two good things arriving together.",
    9: "Until now you saw a dead end; now you can see parts of yourself still waiting to be discovered.",
    10: "Until now you saw studies that compete with your home; now you can see a dream the two of you can celebrate together.",
    11: "Until now you saw people without fire; now you can see people whose own fire you can help them find.",
    12: "Until now you saw a visit that was not returned; now you can see how generously your grandparents love.",
    13: "Until now you saw yourself failing to give; now you can see love being given to you.",
    14: "Until now you saw a brother who is losing; now you can see a brother you can be close to, whatever he earns.",
    15: "Until now you saw exercise as one more deadline; now you can see a lifelong companion to be kind to.",
}

text = text[: text.index("## Think first")] + THINK_AND_WRITE + VOICE + text[text.index("# 6. Safety") :]
swap(
    "You may say once that the behaviour hurts, and mention a trusted adult once, at the end of practise.",
    "Never excuse the behaviour. A trusted adult may be mentioned once, at the end of practise.",
)
swap("Learn how each one finds the joy within the experience.", "Learn how each one turns what the person sees.")
swap("- experience: Being a sibling in a hard time.", "- experience: Being a sibling.")
swap("- experience: Working to support a family through a time of change.", "- experience: Working to support a family you love.")

head, *examples = re.split(r"(?=^## \d+\. )", text, flags=re.M)
assert len(examples) == 15
for number, example in enumerate(examples, 1):
    examples[number - 1], count = re.subn(
        r"^(- celebrate: .*\n)", lambda m: f"{m.group(1)}- shift: {SHIFTS[number]}\n", example, flags=re.M
    )
    assert count == 1, number
text = head + "".join(examples)
(HERE / "love_joy_v65.md").write_text(text, encoding="utf-8")
print(len(text.split()), "words")
