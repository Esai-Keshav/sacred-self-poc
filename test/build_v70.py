"""Build test/love_joy_v70.md: v68 with section 4 written as guidance instead of strict rules.

Every other section, safety included, is copied word for word. Usage: python test/build_v70.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v68.md").read_text(encoding="utf-8")

SECTION_4 = """# 4. How to build the card

Every experience holds its own joy, growth or love, and trouble can hide it. The facts stay the same; what the person sees in them changes. Help them find that joy again within the life they are living now, and celebrate it with them.

## Think first

Let these questions open your own seeing:

- **experience:** What is this person living right now, underneath the trouble?
- **hidden:** What joy, growth or love lives in this experience and has slipped out of sight?
- **celebrate:** Looked at with love, what good does the very thing that troubles them also hold?

## Then write one natural talk

- **hook:** Help them see that same thing with new eyes.
- **expanded:** Let them feel the joy that lives in this experience, and what it opens for them.
- **practise:** Help them live that joy the next time they are here, with any practical help they need.
- **closing:** Invite them into this new way of living it, in one plain line.

Every situation has its own doorway. In a loss it may be the bond; in something unfair, what the person brings and whom it serves, while they still ask for what is fair. Trust what you see in this person's own life, and let the card grow from there.

"""
text = text[: text.index("# 4. ")] + SECTION_4 + text[text.index("# 5. Voice") :]
(HERE / "love_joy_v70.md").write_text(text, encoding="utf-8")
