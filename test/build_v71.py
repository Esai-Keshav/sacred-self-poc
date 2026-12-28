"""Build test/love_joy_v71.md: v68 plus the client's student card as example 16 and four small wording changes.

Everything else is copied word for word. Usage: python test/build_v71.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v68.md").read_text(encoding="utf-8")
SWAPS = {
    "What good does the very fact that troubles them also show, already true today?": "What good does the very fact that troubles them also show, already true today? Look also at how far they have already come.",
    "Practical help can follow. If they speak to someone, let them warmly share what would help them.": "Let them appreciate something in themselves too. Practical help can follow. If they speak to someone, let them warmly share how that person's support would help them.",
    "Only the words are easy; the wisdom stays deep.": "Only the words are easy; the wisdom stays deep. Say the joy as true, without \"can be\" or \"if you can\". Keep \"may\" for what others feel or want.",
    "In example 2 the fear of death is an ordinary one, not a wish to die.": "In example 2 the fear of death is an ordinary one, not a wish to die. Example 16 is the client's newest card and shows most clearly how the painful fact itself is turned around.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)

EXAMPLE = """
## 16. Parents' pressure to come first in class

- Problem statement: My parents shout at me to study all the time. They want me to come first in class. I study and get good marks, but it is never enough for them.
- experience: Learning, and growing up through it.
- hidden: The joy of understanding something new and watching yourself grow, hidden by the race for a rank.
- celebrate: The distance they have already travelled, which the same measuring also shows.
- hook: Your parents may be looking at how far you are from coming first, but don't forget to celebrate how far you have already come in your own journey.
- expanded: There is so much joy in understanding something new, discovering your abilities and watching yourself grow. Do not let the pressure of securing a rank take that joy away. Your parents' expectations may come from concern for your future, but you deserve encouragement, not constant shouting.
- practise: After studying today, appreciate one new thing you learned and one effort you are proud of. During a calm moment, tell your parents how much their appreciation would encourage you. If expressing this feels difficult, speak to a trusted adult.
- closing: Discover the joy of learning, beyond the rank.
"""
(HERE / "love_joy_v71.md").write_text(text.rstrip() + "\n" + EXAMPLE, encoding="utf-8")
