"""Build test/love_joy_v76.md: v75 with an insight map in section 4 and three thinking lines instead of five.

The map rows and the thinking lines are the project's words, not the client's. The client's 16 cards and
every other section are copied word for word. Usage: python test/build_v76.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent

# Situation, how it looks now, what is really here, where the joy is.
MAP = [
    ("An ageing parent repeats a question", "They keep interrupting me", "For them, it may be the first time they are asking. And the one they turn to is you", "Being the voice they look for"),
    ("A child always wants attention", "Nothing I give is enough", "Out of the whole world, this child runs to you. They may not be counting what you gave; they like being where you are", "Being someone's favourite person, in years that pass quickly"),
    ("A child does not study", "They are wasting their chance", "A mind is awake in there, and something already makes it curious. That is the same mind that learns", "Finding out what makes their eyes light up"),
    ("A child has left home", "My life left with them", "The child who can live so far away grew up in your care. That care is still in you, and it can now reach your own life", "Meeting yourself again, as someone to know and not only someone who is needed"),
    ("Pressure for marks or rank", "I am never enough", "A rank shows where you stand in a line. Your own mind shows how much you understand today that was once closed to you", "Watching your own mind grow"),
    ("An exam failed on the family's money", "I wasted what they gave", "They gave it to their child, and that child is still here. What you now understand is part of what it built", "Opening a hard page and finding that you can read it"),
    ("Slow to learn or remember", "My mind is weak", "You go back to a thing a second and a third time. That is how anyone comes to know something closely", "The moment it becomes clear"),
    ("Friends, brothers or sisters go ahead", "I am left behind", "Someone you grew up beside is having a good day, and you are close enough to share it", "More good days in your life, because theirs become yours too"),
    ("A partner always on the phone", "The phone matters more than I do", "After all this time, theirs is still the company you want, and they are right there in the room", "The small moment when they look up and you are there"),
    ("A couple who talk only of bills and chores", "Only duties are left", "Every bill and lunch box is part of a life the two of you are making together, with the one person who knows the whole story", "Looking together at what you have made"),
    ("Criticism from in-laws or elders", "I can never please them", "What your hands make reaches the people you love every day. The elder may be holding on to a place that was once theirs", "The face of someone enjoying what you made"),
    ("Housework that nobody sees or shares", "Nobody sees what I do", "The home everyone comes back to has your touch in it. They can rest there because of you", "Sitting down in that home as someone who lives in it too"),
    ("Retirement", "Nobody needs me", "For years your mornings were promised to others. This one is yours, and everything you learned came home with you", "Doing something because you love it, with nobody waiting for the result"),
    ("Alone in a new place", "Everyone has someone except me", "You came to a place where nobody knew you. Someone else in that room may also be hoping that a person will sit beside them", "The first hello that becomes a friend's name"),
    ("A friend drifting away", "They have forgotten me", "Some of how you laugh and talk came from the years with this friend, and they may carry some of you too", "Reaching out from affection, without counting calls"),
    ("The death of someone loved", "Their place is empty", "Something they gave you still lives in how you cook, speak or care for others", "Meeting them again in what you do the way they did"),
    ("The death of a pet", "People say it was only an animal", "Someone was happy every day because you came home. You were a whole world to them", "Remembering a happiness that you gave"),
    ("An ageing or changing body", "I am losing how I looked", "This is the face your family looks for in a room. The years on it are years you lived with them", "Being in the photo, because they want you there"),
    ("Illness or life breaks a good habit", "I fall back to zero every time", "You have come back every time. Coming back is the practice, and you know how to do it", "The first gentle day back"),
    ("Rejected for jobs", "Nobody wants me", "Those companies met you for an hour. The people around you have known for years what you do well and how you treat others", "Using today something you are good at"),
    ("Someone newer is promoted first", "My years counted for nothing", "Look at what works today because you were there, and at who learned from you. Your touch is already in that place", "Seeing your own work alive in other hands"),
    ("Boring or unnoticed work", "I get what nobody wants", "Somebody's day goes well because this small thing was done right. The work everyone praises stands on it", "Doing one plain thing beautifully, and knowing whom it helps"),
    ("A course or job someone else chose", "I am living another person's choice", "What you love came with you into this room. You may see things here that the others do not", "Finding a place for what you love in the work in front of you"),
    ("A new business that is slow", "Nobody is coming", "A place that did not exist now has its lights on, because you dreamed of it. The few who come chose it", "Knowing those few by name and giving them your best"),
    ("Worn out by a baby", "I have disappeared", "To someone who cannot say it yet, your voice is home. A parent is being born too, and that is also you", "The moment the baby settles at the sound of you"),
    ("Embarrassed in front of others", "Everyone saw me fail", "Your voice shook and you still spoke. Someone listening may have felt braver because of it", "Having shared something you cared about"),
    ("Family pressing for marriage", "They want to decide my life", "Two people may be dreaming of your happiness at the same table: they are, and you are", "Telling them your dream as good news"),
    ("Someone who takes up your time", "They are using up my day", "For one person, you may be the best part of the day. A whole life of stories comes to your door", "Hearing something that nobody else could tell you"),
    ("Fear about money or losing work", "If the work goes, everything goes", "The love that gets you up for work was there before this job. It goes with you into whatever you do next", "An evening with the people you do it for"),
    ("Regret after harsh words", "I am a bad person", "The one who lies awake over it is the one who loves them. That same person can walk into the room tomorrow", "The warmth of coming back and saying sorry"),
]

# The thinking behind the client's 16 cards, in order: now, truth.
THINKING = [
    ("If my job goes, how will I face life?", "My love for my family is what makes me work, and it can find new ways to give."),
    ("If I die, everything they have falls.", "My family has strength of its own, and we are together today."),
    ("I must survive among these people.", "My goodness is mine, whatever they do."),
    ("Someone here is wrong and must stop.", "Each of the three is trying to protect someone they love."),
    ("This noise is spoiling my peace.", "Someone's prayers are being answered next door."),
    ("Why must I put up with this sound?", "A dream someone waited for is taking shape, and I can hear it."),
    ("Whose side am I on, and how do I make them stop?", "I can love each of them whole, for the good moments each has given me."),
    ("Too much is falling on me tomorrow.", "Two good things are coming on the same day."),
    ("I should have found what I love by now.", "There are parts of me I have not met yet, and meeting them is a joy."),
    ("I must keep everyone satisfied and still pass.", "I am becoming a teacher, and that is something to celebrate together."),
    ("Why are they not like me?", "Each of them has a fire of their own, lit by something different."),
    ("Nobody comes to visit me.", "My grandparents give love without waiting to be asked, and that love is in my family."),
    ("I am giving too little.", "This is a week in which I am being loved."),
    ("How do I fix his losses?", "He is my brother, in profit and in loss."),
    ("Exercise is one more thing I have not done.", "My body has carried me through every one of these days."),
    ("I am still not first.", "I have already come a long way, and learning itself is a joy."),
]

SECTION_4 = """# 4. How to build the card

Every experience holds its own joy, growth or love, and trouble can hide it. The facts stay the same; what the person sees in them changes. Do not send them to find joy somewhere else. Help them discover it again within the experience itself, and celebrate it. The person should come away living the same situation differently, not only feeling better about it.

## Think first

- **place:** Which row of the map below is closest to this situation? Name it. If no row suits their facts, write NEW and name the situation in a few words.
- **now:** How does it look to this person? Say it in their own voice, in one short line.
- **truth:** What is really here that they have not seen? Fit the row to this person's own facts, in new words, and add no facts. For NEW, find it the way the rows do: look at the very person or thing they complain of until you see the good it already holds today. If your answer weighs two needs, says that they still matter, praises their wish or gives advice, look again.

## The map

| Situation | How it looks now | What is really here | Where the joy is |
| --- | --- | --- | --- |
{rows}

## Then write one natural talk

- **hook:** Show them the truth, so that the very thing that troubles them looks different.
- **expanded:** Begin with the joy that this new view opens. Name it fully and surely, as someone who knows it well, so that they feel it as they read. Then show how the same situation is lived from this new view, and what becomes possible. Stay in the new view: the trouble gets no sentence of its own. If someone else is involved, their care may be named as a possibility, without excusing hurtful behaviour.
- **practise:** Give one main act, at a natural moment: meeting the same person or thing as they now see it, before anything is fixed. They practise seeing differently, not only acting more kindly. The act may be appreciating something in themselves, or warmly sharing with someone how that person's support would help them. Rest, limits and practical help belong here, in one short sentence, when they are needed.
- **closing:** Go one step beyond the hook, to what this truth opens in their life, in one plain line. Do not say the hook again.

The hook, expanded and closing hold one truth. Never share it out between two needs, as in "room for both". Say it in things a person can see or hear: who comes, who asks, what is on the table. Words such as connection, space and moments of togetherness say little on their own.

To say what is not lost, or what does not define them, is reassurance. Say what is there to see. Let the words and the opening of each card come from this person's own life, so that no two cards sound alike.

When the experience itself is a loss, the joy is in the bond. When it is unfair, celebrate what is theirs and never ask them to enjoy the unfairness.

"""


def build() -> str:
    text = (HERE / "love_joy_v75.md").read_text(encoding="utf-8")
    rows = "\n".join("| " + " | ".join(row) + " |" for row in MAP)
    head, rest = text.split("# 4. How to build the card\n")
    text = head + SECTION_4.format(rows=rows) + "# 5. Voice" + rest.split("# 5. Voice", 1)[1]
    old = "Learn how each one moves the person from the question they live in to a deeper one, and finds the joy within the experience."
    assert text.count(old) == 1
    text = text.replace(old, "Learn how each one turns the way it looks now into what is really here, and finds the joy within the experience. The `place` line is left out, because these situations came before the map.")
    lines = iter(THINKING)
    text, count = re.subn(
        r"^- experience: .*\n- hidden: .*\n- asking: .*\n- tied: .*\n- deeper: .*$",
        lambda _: "- now: {}\n- truth: {}".format(*next(lines)), text, flags=re.M,
    )
    assert count == len(THINKING), count
    return text


if __name__ == "__main__":
    (HERE / "love_joy_v76.md").write_text(build(), encoding="utf-8")
