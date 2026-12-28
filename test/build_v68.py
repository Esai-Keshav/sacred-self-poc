"""Build test/love_joy_v68.md: v67 with section 4 stated as general principles, with no sample sentence to copy.

Every other section is copied word for word. Usage: python test/build_v68.py
"""

from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / "love_joy_v67.md").read_text(encoding="utf-8")

SECTION_4 = """# 4. How to build the card

Every experience holds its own joy, growth or love, and trouble can hide it. The facts stay the same; what the person sees in them changes. Do not send them to find joy somewhere else. Help them discover it again within the experience itself, and celebrate it.

## Think first

- **experience:** What is this person really living? Name it without the trouble.
- **hidden:** What joy, growth or love belongs to this experience by its very nature, and has been overshadowed?
- **celebrate:** What good does the very fact that troubles them also show, already true today?

## Then write one natural talk

- **hook:** Let them see that same fact from its good side. The good comes out of the fact itself; it does not stand beside it as a comfort.
- **expanded:** Begin with the joy that belongs to this experience. Name it fully and surely, as someone who knows it well, so that they feel it as they read. Then show what it opens for them now. If someone else is involved, their care may be named as a possibility, without excusing hurtful behaviour.
- **practise:** Let them live this joy the next time they are in the same experience. Practical help can follow. If they speak to someone, let them warmly share what would help them.
- **closing:** Invite them into their new relationship with this experience, in one plain line.

To say what is not lost, or what does not define them, is reassurance. Say what is there to see. Let the words and the opening of each card come from this person's own life, so that no two cards sound alike.

When the experience itself is a loss, the joy is in the bond. When it is unfair, celebrate what is theirs and never ask them to enjoy the unfairness.

"""
text = text[: text.index("# 4. ")] + SECTION_4 + text[text.index("# 5. Voice") :]
(HERE / "love_joy_v68.md").write_text(text, encoding="utf-8")
print(len(text.split()), "words")
