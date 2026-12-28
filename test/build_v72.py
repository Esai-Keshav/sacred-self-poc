"""Build test/love_joy_v72.md: v71 with 'celebrate' replaced by the question the person lives in and a deeper one.

The client's card text and every section except 4 and 8 are copied word for word. Usage: python test/build_v72.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v71.md").read_text(encoding="utf-8")

# (asking, deeper) for each example, in order, written from what the client's own card already does.
QUESTIONS = [
    ("How will I survive if my job goes?", "What love makes me work at all, and how much more can it bring out of me?"),
    ("Who will carry my family if I am gone?", "What strength is already in my family, and what do we share today?"),
    ("How do I survive among these people?", "Who am I among them, whatever they do?"),
    ("Who is wrong here, and how do I stop it?", "Whom is each of us trying to protect?"),
    ("When will this noise stop?", "Whose life is being built here?"),
    ("Why must I put up with this sound?", "Whose long-awaited dream am I hearing?"),
    ("Whose side am I on, and how do I make them stop?", "What do I love in each of them, whatever happens between them?"),
    ("How will I get through everything tomorrow?", "What good things are coming to me tomorrow?"),
    ("Why have I still not found what I love?", "What parts of me have I yet to meet?"),
    ("How do I keep everyone satisfied and still pass?", "What am I becoming, and who can share that joy with me?"),
    ("Why are they not like me?", "What makes each of them come alive?"),
    ("Why does nobody come to visit me?", "What kind of love lives in my grandparents, and in me?"),
    ("Why am I giving so little?", "What love is being given to me?"),
    ("How do I fix my brother's losses?", "Who is my brother to me, with or without his business?"),
    ("How do I fit exercise into my day?", "Who has been carrying me through all these days?"),
    ("How far am I from coming first?", "How far have I already come?"),
]
SWAPS = {
    "- **celebrate:** What good does the very fact that troubles them also show, already true today? Look also at how far they have already come.": "- **asking:** What question is this person living in? Say it in their own voice, in one short line.\n- **deeper:** What deeper question opens their eyes? It is about who they are, who the other person is, or what this life already holds, and its answer is already true today. If its answer is something to do, go deeper.",
    "- **hook:** Let them see that same fact from its good side. The good comes out of the fact itself; it does not stand beside it as a comfort.": "- **hook:** Turn them from the first question to the deeper one, and let them see its answer. Do not ask it; show it.",
    "- **expanded:** Begin with the joy that belongs to this experience. Name it fully and surely, as someone who knows it well, so that they feel it as they read. Then show what it opens for them now.": "- **expanded:** Let them feel the joy that this new view opens, and name what has been hiding it.",
    "- **practise:** Let them live this joy the next time they are in the same experience.": "- **practise:** Let them live from the deeper question the next time they are in the same experience.",
    "- **closing:** Invite them into their new relationship with this experience, in one plain line.": "- **closing:** Leave them with the answer to the deeper question, in one plain line.",
    "Learn how each one finds the joy within the experience.": "Learn how each one moves the person from the question they live in to a deeper one, and finds the joy within the experience.",
}
for old, new in SWAPS.items():
    assert text.count(old) == 1, old
    text = text.replace(old, new)

pairs = iter(QUESTIONS)
text, count = re.subn(r"^- celebrate: .*$", lambda _: "- asking: {}\n- deeper: {}".format(*next(pairs)), text, flags=re.M)
assert count == len(QUESTIONS) == 16
(HERE / "love_joy_v72.md").write_text(text, encoding="utf-8")
