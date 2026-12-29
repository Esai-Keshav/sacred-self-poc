"""Build test/love_joy_v77.md: v76 with every map row rewritten as belief, the one truth that turns it, and a joy to live.

The map rows are the project's words, not the client's. Usage: python test/build_v77.py
"""

from pathlib import Path

HERE = Path(__file__).parent

# Situation, the belief that hurts, what love sees, a joy to live.
MAP = [
    ("An ageing parent repeats a question", "Each question takes something from me", "For them, it may be the first time they are asking. And of everyone, they turn to you", "Answering once as if it were the first time, and watching their face settle"),
    ("A child always wants attention", "Love means giving enough", "Out of the whole world, this child runs to you. You are their favourite place", "Going to them first, before they ask, and laughing together"),
    ("A child does not study", "Their marks tell me who they are", "The person you love is already here, before any mark, curious about something and laughing at something", "Letting them teach you a thing they love"),
    ("A child has left home", "Love means being in their every day", "The love that filled this house grew too big for one house. It now lives where they are, and it lives here, with room for more people, and you are one of them", "Laughing together on the call over something small from both your days"),
    ("Pressure for marks or rank", "I am only as good as my place in the line", "You have been growing all this time, and learning belongs to the one who learns", "Enjoying one thing you understood, for itself"),
    ("An exam failed on the family's money", "I owe them a result", "Their money may have been their love, in the form an exam accepts. Love is given to be received, not repaid. They may be missing your face, not your result", "Sitting beside them, looking at them, and letting them have their child back"),
    ("Slow to learn or remember", "Only quick minds are good minds", "The one who goes slowly stays with what others hurry past. That is how a person comes to love a subject", "The moment it becomes clear"),
    ("Friends, brothers or sisters go ahead", "Their success is the measure of my life", "Someone you love is happy. When joy comes to your circle, it has come near you, and a glad heart gets a share of it", "Celebrating them fully, and letting it be your good day too"),
    ("A partner always on the phone", "If they loved me, they would look up", "The one you chose is right here in the room. Closeness can begin from your side, and nobody has to earn it first", "Sitting close and laughing with them at what they are watching"),
    ("A couple who talk only of bills and chores", "Love is gone when only duties are left", "Every bill and lunch box is love doing its daily work. Two people are building a life for those they love", "Laughing together at something the two of you have come through"),
    ("Criticism from in-laws or elders", "I must win their approval to belong", "You cook and care from love, and that love reaches the plate by itself. The elder may be holding on to a place that was once theirs", "Watching someone you love enjoy what you made"),
    ("Housework that nobody sees or shares", "Love that is not noticed is wasted", "Your care is in the clean cup, the made bed and the way everyone rests when they come in. The whole house lives inside it", "Doing one job side by side and enjoying the company"),
    ("Retirement", "I matter when I am needed", "For years people came for your work. Now whoever comes, comes for you", "Being with someone for no reason except that you are glad of each other"),
    ("Alone in a new place", "Everyone here is complete without me", "Every group began with two people who did not know each other. Someone in that room may be hoping, just as you are", "Being the smile that makes another newcomer glad"),
    ("A friend drifting away", "Whoever calls first loves more and loses", "Every call you make is love already given, and a heart that calls first is an open one", "Calling only to make them laugh"),
    ("The death of someone loved", "Our love stopped with them", "The love they gave you is still moving, in how you cook, speak and care for others", "Setting the table their way and telling one of their stories"),
    ("The death of a pet", "It is foolish to grieve this much", "Someone was happy every day because you came home. You were a whole world to them", "Telling someone the funniest thing they ever did"),
    ("An ageing or changing body", "I must look as I did to be lovely", "This is the face your family looks for in a room. They see the one who loves them", "Being in the photo, close to them and laughing"),
    ("Illness or life breaks a good habit", "One break takes me back to zero", "What you love has waited for you every time, like a friend who never asks where you were", "Being welcomed by it on the first gentle day back"),
    ("Rejected for jobs", "Their no tells me what I am worth", "The people who love you never interviewed you. They chose you long ago", "An evening with those people, simply as the one they love"),
    ("Someone newer is promoted first", "What I give counts only when it is rewarded", "What you gave is alive there, in the work that runs well and in the people you helped to grow", "Being glad at the growth of someone you had a hand in"),
    ("Boring or unnoticed work", "Only work that is praised is worth doing", "Somebody's day goes well because this small thing was done with care", "Doing it beautifully, with that person in mind"),
    ("A course or job someone else chose", "My own life has been put away", "What you love came with you into this room. You may see things here that the others do not", "Letting what you love play inside the work in front of you"),
    ("A new business that is slow", "Empty chairs mean my dream has failed", "Each person who walks in is a guest in a dream that is already alive", "Knowing them by name and serving them like guests at home"),
    ("Worn out by a baby", "I have disappeared", "To someone who cannot say it yet, your voice is home. A parent is being born too, and that is also you", "The moment the baby settles at the sound of you"),
    ("Embarrassed in front of others", "They saw my weakness", "They saw a person, and people warm to a person. Your shaking voice may have made someone feel less alone", "Smiling about it with someone who was there"),
    ("Family pressing for marriage", "We are on opposite sides", "Two people may be dreaming of your happiness at the same table: they are, and you are", "Telling them your dream as good news"),
    ("Someone who takes up your time", "My day is being taken from me", "For one person, you may be the best part of the day. A whole life of stories comes to your door", "Asking for the story they have never told you"),
    ("Fear about money or losing work", "My job is what holds my family", "Love holds your family, and work is one of its hands. It has others", "An evening with them as someone they love, not only as the one who earns"),
    ("Regret after harsh words", "A loving person would never have said that", "What aches in you tonight is love, and it already knows the way back to them", "Saying sorry, and staying to enjoy their company"),
]

SWAPS = {
    "- **now:** How does it look to this person? Say it in their own voice, in one short line.":
        "- **now:** What do they believe about love, worth or joy that makes this hurt? Say it in their own voice, in one short line. Look at their strongest words.",
    "- **truth:** What is really here that they have not seen? Fit the row to this person's own facts, in new words, and add no facts.":
        "- **truth:** What does love see here that turns this belief around? Fit the row to this person's own facts, in new words, and add no facts. If their message holds a second pain, let the same truth reach it.",
    "praises their wish or gives advice, look again.":
        "praises their wish, gives advice, or rests their worth on what they learned, did or achieved, look again.",
    "| Situation | How it looks now | What is really here | Where the joy is |":
        "| Situation | The belief that hurts | What love sees | A joy to live |",
    "Show them the truth, so that the very thing that troubles them looks different.":
        "Open with the truth, never with the pain, so that the very thing that troubles them looks different.",
    "Begin with the joy that this new view opens.":
        "Say something the hook has not said. Begin with the joy that this new view opens.",
    "Then show how the same situation is lived from this new view, and what becomes possible.":
        "Then take the thing in their message that hurts most and give it its new meaning.",
    "Give one main act, at a natural moment: meeting the same person or thing as they now see it, before anything is fixed. They practise seeing differently, not only acting more kindly. The act may be appreciating something in themselves, or warmly sharing with someone how that person's support would help them.":
        "Give one main act, at a natural moment, in which they live this love and enjoy it, with the person in their story when there is one. It is a moment to live, not a review, a plan or a talk about the problem. It may be appreciating something in themselves, or warmly sharing how someone's support would help them.",
}


def build() -> str:
    text = (HERE / "love_joy_v76.md").read_text(encoding="utf-8")
    for old, new in SWAPS.items():
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    head, rest = text.split("| --- | --- | --- | --- |\n")
    rows = "\n".join("| " + " | ".join(row) + " |" for row in MAP)
    return head + "| --- | --- | --- | --- |\n" + rows + "\n\n## Then write" + rest.split("\n## Then write", 1)[1]


if __name__ == "__main__":
    (HERE / "love_joy_v77.md").write_text(build(), encoding="utf-8")
