"""Build test/love_joy_v75.md: the live v74 with a `tied` step, so the card opens the belief that joins the trouble to something larger.

Everything else is copied word for word. Usage: python test/build_v75.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v74_live.md").read_text(encoding="utf-8")
SWAPS = {
    "- **deeper:** What deeper question opens their eyes? Ask it": "- **tied:** What two things has this person tied together as if they were one, so that when one is troubled the other seems lost? Name both.\n- **deeper:** What deeper question unties the two and opens their eyes? Ask it",
    "and what good does it hold today? If its answer": "and what good does it hold today? When they have lost sight of their own life, ask it about that life instead. If its answer",
    "Turn them from the first question to the deeper one, and let them see its answer. Do not ask it; show it.": "Turn them from the first question to the deeper one, and let them see its answer: the larger truth that appears once the two are untied. Do not ask it; show it.",
    "Then name what has been hiding it, and show what becomes possible when they see this way.": "Then show how the same situation is lived from this new view, and what becomes possible. Stay in the new view: the trouble gets no sentence of its own.",
    "Let the first step be living this new view: meeting the same person or thing as they now see it, before anything is fixed. Let them appreciate something in themselves too. Practical help can follow. If they speak to someone, let them warmly share how that person's support would help them.": "Give one main act, at a natural moment: meeting the same person or thing as they now see it, before anything is fixed. They practise seeing differently, not only acting more kindly. The act may be appreciating something in themselves, or warmly sharing with someone how that person's support would help them. Where practical help is needed, add it in one short sentence.",
    "Leave them with the answer to the deeper question, in one plain line.": "Go one step beyond the hook, to what this truth opens in their life, in one plain line. Do not say the hook again.",
    "\n# 5. Voice": "\nBefore you finish, ask: would this person now live the same situation differently, or only feel better about it? If only better, return to **tied**.\n\n# 5. Voice",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)

# One line for each example, in order.
TIED = [
    "This job, and their power to care for the family.",
    "Loving the family, and being its only strength.",
    "How colleagues behave, and who they themselves become at work.",
    "The angry voice, and the care behind it.",
    "The noise, and the people whose lives are being built.",
    "The disturbance, and the dream taking shape behind it.",
    "The parents' fights, and the child's own love for each parent.",
    "The pressure of managing the day, and the good things arriving in it.",
    "Having found a passion, and having a life worth enjoying now.",
    "Keeping a spotless home, and deserving time for her own growth.",
    "Matching the leader's speed, and having a fire of one's own.",
    "Who visits whom, and how much love there is.",
    "Giving an equal share, and belonging to the family.",
    "The brother's business, and the brother himself.",
    "Exercise as a duty, and the body that enjoys moving.",
    "Coming first, and the joy of learning and growing.",
]
lines = iter(TIED)
text, count = re.subn(r"^(- asking: .*)$", lambda m: f"{m.group(1)}\n- tied: {next(lines)}", text, flags=re.M)
assert count == len(TIED), count
(HERE / "love_joy_v75.md").write_text(text, encoding="utf-8")
