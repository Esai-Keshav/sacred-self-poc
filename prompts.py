from datetime import datetime
from pathlib import Path

import config

PROMPT_DIR = Path(__file__).parent / "prompt"

# Rules shared by every perspective. Each perspective adds one <name>.md file.
COMMON_FILE = "language_common.md"
PERSPECTIVE = "willingness"

LANGUAGE_FILES = {
    "v1": "language_v1.md",
    "v2": "language_v2.md",
    "v4": "language_v4.md",
    "v5": "language_v5.md",
}

# Placed above the language guide so the model knows which rules win when they clash.
PRECEDENCE = (
    "The guide below sets wording and tone only. If it conflicts with Who you are, Crisis exception, "
    "Scope, Grounding or Card fields above, those win. Example responses inside the guide "
    "show voice only; their length, number of questions and layout do not apply."
)

EXAMPLES: list[dict] = [
    {
        "thought": "My husband doesn't appreciate anything I do for the family.",
        "expanded": (
            "Feeling unseen after years of giving quietly is a real ache, and it shows how much "
            "you care. Wanting to be noticed is a fair need, not a weakness.\n\n"
            "Your part is speaking what you need, calmly and clearly. How your husband responds is not yours "
            "to carry. You do not have to wait for the perfect moment, only a calm one.\n\n"
            "One clear sentence can open a door."
        ),
        "hook": (
            "Your giving has been steady, and it hurts to feel unseen. Strength grows when you "
            "ask for what you need, one clear sentence at a time."
        ),
        "practise": (
            "In 3 days, choose one calm moment and tell your husband one thing you would like noticed."
        ),
    },
    {
        "thought": "My colleague got promoted instead of me. I feel jealous and inferior.",
        "expanded": (
            "Jealousy and feeling small are heavy, and they show how much you care about growing. "
            "One promotion does not decide your worth. Your colleague's rise has not taken anything "
            "from you.\n\n"
            "You can still learn even from the people you envy. Look at what they do well, "
            "and learn from it without comparing. Then ask your manager what ready looks like.\n\n"
            "Keep your own light steady today."
        ),
        "hook": (
            "Jealousy shows where your heart is ready to grow. Notice one clear thing your "
            "colleague does well this week, and let it steady you today."
        ),
        "practise": (
            "Within 5 days, ask your manager what a strong case for the next level would look like."
        ),
    },
]

# Same thoughts as EXAMPLES, in the spoken v4 voice. Examples sit last in the prompt,
# so old-voice examples would pull the model away from the v4 guide.
EXAMPLES_V4: list[dict] = [
    {
        "thought": EXAMPLES[0]["thought"],
        "expanded": (
            "The day ends. The work is done. And nobody mentions it. After enough evenings "
            "like that, you start to wonder if anyone is looking. There is nothing wrong in "
            "wanting a thank you.\n\n"
            "Maybe your husband has stopped noticing. Maybe the words do not come easily. "
            "How your husband responds is not yours to carry. But your need can stay soft "
            "and steady, without any fight at all."
        ),
        "hook": (
            "Wanting to be seen is not a weakness. You have cared for this family, and what "
            "you need deserves a place in it too."
        ),
        "practise": "In 3 days, tell your husband one thing you would like noticed.",
    },
    {
        "thought": EXAMPLES[1]["thought"],
        "expanded": (
            "Each time that new title comes up, you feel smaller. You wanted to grow too. "
            "There is no shame in feeling jealous about that.\n\n"
            "Their rise has not taken anything from you. And look closely, because jealousy "
            "points to what you want next. Even the person you envy can teach you something. "
            "You have time to find your own way here."
        ),
        "hook": (
            "Jealousy only shows how much you care about growing. Another person's promotion "
            "has not closed your road, and there is still plenty for you to learn."
        ),
        "practise": EXAMPLES[1]["practise"],
    },
    {
        "thought": "My son is in Class 9 and refuses to study. Every evening ends in a fight.",
        "expanded": (
            "Evening comes and the books come out. Within minutes, the voices go up. And the "
            "fight stays with you long after. There is no shame in being worried for your "
            "child.\n\n"
            "Maybe your son feels the pressure more than the lessons. Maybe something in class "
            "has become hard. When we push a river, it pushes back. You can keep caring and "
            "loosen your grip a little."
        ),
        "hook": (
            "Your worry comes from how much you love your child. A calmer home can hold that "
            "worry, and your son can feel safe enough to try."
        ),
        "practise": "By Thursday, ask your son which subject feels hardest right now.",
    },
    {
        "thought": (
            "I look after my father since his stroke and work full time. "
            "I get angry with him and then feel guilty."
        ),
        "expanded": (
            "The office ends and the second shift begins at home. Somewhere in that long day, "
            "your temper slips. Then the guilt sits with you. There is no shame in reaching "
            "your limit.\n\n"
            "Look at what you carry every single day. A person who cares this much also runs "
            "out sometimes. Your father needs you, and you need looking after too. You were "
            "never built to do this alone."
        ),
        "hook": (
            "Anger on a long day takes nothing from your love. You have stayed beside your "
            "father through all of this, and you can lean on someone too."
        ),
        "practise": "Within 7 days, ask one relative to sit with your father for an hour.",
    },
    {
        "thought": "I was laid off at 46 after 19 years in one company. I haven't told my family yet.",
        "expanded": (
            "Nineteen years of the same road to the same desk, and then it stops. Now you carry "
            "that news home and keep it behind your face. That is a lonely thing to hold.\n\n"
            "There is no shame in needing a little time. The company let go of you. All that "
            "you learned in those years did not leave with the job. And you need not carry "
            "this by yourself."
        ),
        "hook": (
            "Nineteen years of work cannot be taken back by anyone. What you learned and who "
            "you became walk with you into whatever comes after this."
        ),
        "practise": "Within 5 days, tell one person at home about losing the job.",
    },
    {
        "thought": "We broke up three months ago and I still check their profile every night.",
        "expanded": (
            "It gets quiet, and the phone is in your hand again. One look, you say, and "
            "then you are scrolling. Three months is not long for a heart. There is nothing "
            "foolish in this ache.\n\n"
            "But each look opens it all over again. A wound cannot close if we keep lifting "
            "the bandage. You cared deeply, and that care can slowly turn back toward you."
        ),
        "hook": (
            "Missing someone is only love with nowhere to go. You can keep what was good in "
            "it and still give your evenings back to yourself."
        ),
        "practise": "Within 2 days, mute their profile on your phone.",
    },
    {
        "thought": "I got a job offer in Bengaluru, but my parents would be alone in Madurai. I can't decide.",
        "expanded": (
            "You open the offer letter and feel glad for a moment. Then you picture the house "
            "in Madurai, and the gladness gets mixed with worry. There is nothing selfish in "
            "wanting both.\n\n"
            "We want the choice that hurts nobody, and sometimes that choice is not there. So "
            "notice which road feels tight and which feels light. Your love for your parents "
            "goes with you, whichever way you turn."
        ),
        "hook": (
            "Both pulls in you come from a good place. You want to grow and you want to care, "
            "and one clear choice can hold both."
        ),
        "practise": "By Friday, list what you would gain and lose in each city.",
    },
    {
        "thought": "I sent the wrong invoice to a client and my boss found out. I keep replaying it.",
        "expanded": (
            "You pressed send, and that was that. Now that moment keeps coming back, and each "
            "time you feel it again. There is no shame in slipping at work.\n\n"
            "A wrong invoice is an error on paper. You are far more than that one bad moment. "
            "And the replay cannot change what was sent. But the care behind it can go into "
            "your very next piece of work."
        ),
        "hook": (
            "One wrong invoice says very little about your whole work. The worry you feel "
            "comes from wanting to do right by the people you work for."
        ),
        "practise": "By Wednesday, write a short checklist for sending invoices.",
    },
    {
        "thought": "I failed NEET for the second time and my relatives keep asking about my rank.",
        "expanded": (
            "The phone rings, or someone drops by, and the same question comes again. And each "
            "time, a little part of you curls inward. There is no shame in being hurt by "
            "this.\n\n"
            "Maybe your relatives ask out of habit. Maybe they do not know how it lands. Two "
            "attempts took real courage from you. And a rank is one number on one day."
        ),
        "hook": (
            "Trying twice at something this hard takes a brave heart. A rank can tell you "
            "about one exam, and nothing about what you can still become."
        ),
        "practise": "By Sunday, write one short reply for relatives who ask about your rank.",
    },
    {
        "thought": "My mother-in-law criticises my cooking in front of guests and everyone stays silent.",
        "expanded": (
            "The plates go around, and then that remark comes. Nobody at the table says a "
            "word. And you are left sitting with it. There is nothing wrong in wanting respect "
            "in your own home.\n\n"
            "Maybe your mother-in-law speaks without thinking. Maybe this is how they were "
            "spoken to once. You cannot change their habit. But your voice can be soft and "
            "firm together, and you can use it."
        ),
        "hook": (
            "A remark at the table cannot measure your worth. You can stay gentle with your "
            "family and still stand up for your own dignity."
        ),
        "practise": "Within 4 days, ask for any cooking comments to come to you privately.",
    },
    {
        "thought": "I run a small tailoring shop. Since the new mall opened, customers have reduced and I'm losing hope.",
        "expanded": (
            "The shutter goes up and you look at the road. The hours pass with fewer people "
            "stepping in. Watching that every day wears a person down. There is no shame in "
            "losing heart.\n\n"
            "But you have kept this shop running with your own skill. A mall cannot know a "
            "customer the way you do. Some people still want someone who remembers their "
            "measurements. Your work has a place."
        ),
        "hook": (
            "A big mall cannot copy the care in your stitching. Your own way of working has "
            "its own shine, and the people you serve can feel it."
        ),
        "practise": "Within 3 days, phone one regular customer to ask what they need stitched.",
    },
    {
        "thought": "Since I retired and my children moved abroad, the house is so quiet. I feel useless.",
        "expanded": (
            "The morning comes, and nothing is waiting for you. The rooms that were once full "
            "are silent now. There is nothing strange in missing being needed.\n\n"
            "All those years, people leaned on you. What you know did not retire with you. "
            "Somewhere close by, a person could use exactly that. And giving it may lift this "
            "heaviness a little, the way opening a window changes a room."
        ),
        "hook": (
            "A quiet house has not emptied what you carry inside. You have years of knowing "
            "how to do things, and someone near you could learn from them."
        ),
        "practise": "By Saturday, offer to teach a neighbour's child something you know well.",
    },
]



# Assuring, encouraging v5 cards, rewritten from client feedback in feedback.md. Practise is one
# action through the five checkpoints: context, change, instruction, continuation, capability.
EXAMPLES_V5: list[dict] = [
    {
        "thought": (
            'My daughter never shows passion in solving. She is always stuck with the '
            'problem and busy blaming. When we want to help she resists. She is 13 years '
            'old.'
        ),
        "expanded": (
            "Your daughter's resistance is not against you. It is a young person asking "
            'life to let her find her own strength.\n\nSo offer belief, not answers. Your '
            'calm trust tells her that problems are teachers, not threats. Be willing to '
            'watch a struggle without rescuing it, and the will to act grows from inside.'
        ),
        "hook": (
            'Your daughter needs your belief more than your solutions. Step back with '
            'trust, and let her learn the strength to solve problems herself.'
        ),
        "practise": (
            'Each time your daughter brings you a problem, hold the intention to believe '
            'rather than fix. Listen fully, then hand it back.\n\nYou can say: "I believe you'
            ' can find a way through this. I am right here if you want to think it through '
            'together."\n\nBelief given freely becomes strength your daughter discovers from '
            'within, in her own way.'
        ),
    },
    {
        "thought": (
            'My discipline always gets shaken by my sickness. When I pick up momentum, I '
            'suddenly fall sick and lose my practice for two weeks. After that it is hard '
            'to find the rhythm again.'
        ),
        "expanded": (
            'Your body is not breaking your discipline. It is asking for a deeper one. A '
            'discipline that survives only good days is fragile, and these interruptions '
            'refine it.\n\nSo stop counting what was lost. Life is teaching you to begin '
            'again without judgment. Be willing to meet each new start as part of the '
            'practice itself.'
        ),
        "hook": (
            'Illness does not interrupt your practice, it becomes your practice. Let each '
            'return deepen your discipline, and begin again with a willing heart every '
            'time!'
        ),
        "practise": (
            'Each time you recover from illness, begin with the intention to offer your '
            'practice, not to recover lost ground. Do whatever your body allows that first '
            'day, and let it be complete as it is, however small. If illness is ongoing, check with a '
            'doctor first.\n\nWhat interrupts your practice is also part of your practice, '
            'and it deepens you.'
        ),
    },
    {
        "thought": (
            'There is too much office politics. I am unable to survive. At the same time I '
            "should stick around, as I can't afford to lose my job."
        ),
        "expanded": (
            'Behind office politics often lie insecurity, fear and the need for '
            'recognition. See these human struggles rather than enemies, and their '
            'behaviour holds less power.\n\nSo let your work be an offering, not a battle '
            'for validation. Your part is to stay sincere inside the game. Be willing to '
            'learn that, and it travels with you anywhere.'
        ),
        "hook": (
            'You need not become like them to survive among them. Let this place '
            'challenge your skills, but never change the deep goodness within you.'
        ),
        "practise": (
            'Every morning, enter your workplace with the intention to contribute rather '
            "than compete. Each time someone's behaviour pulls at you, remember it is their"
            ' struggle, not your instruction. Avoid gossip, record your contributions and '
            'quietly build other career options. Keep your work honest and your word '
            'clear.\n\nLet this place experience your goodness without you absorbing any of '
            'its negativity.'
        ),
    },
    {
        "thought": (
            'I feel nobody respects my suggestions. I always adjust, even when all know I '
            "am logically right. I don't feel like adjusting anymore. I feel like dumping "
            'my anger on all.'
        ),
        "expanded": (
            'Being right was never the real goal. Contribution is. When your worth hangs on'
            ' being agreed with, every unheard idea becomes a battle.\n\nSo offer your idea '
            'fully, then let it go. The result belongs to the group, but your sincerity '
            'belongs to you. Stay willing to hear better ideas, and your voice becomes '
            'trusted.'
        ),
        "hook": (
            'Your ideas are an offering, not a fight to win. Give them freely, release '
            'whether they are taken, and your dignity stays whole whatever the room '
            'decides.'
        ),
        "practise": (
            'Before each discussion, hold the intention to contribute, not to be proven '
            'right. Share your idea once, clearly, then listen fully before replying.\n\nYou '
            'can say: "Here is what I think could work. I am open to other ideas too, '
            'whoever\'s idea it is, and I will help test each one."\n\nAn idea offered '
            'freely carries more weight than one defended fiercely.'
        ),
    },
    {
        "thought": (
            "My group members don't contribute anything, but I get blamed for everything."
        ),
        "expanded": (
            'Wanting fairness shows real integrity, and that integrity can hold the group '
            'together. Blame shows where clarity is missing, and you can bring '
            'it.\n\nSo let your work be your offering, done fully whether or not others '
            'match it. Your part is your own share and an honest word, not their effort.'
        ),
        "hook": (
            'Blame cannot stick when your own work is clear. Do your share fully, ask for '
            'theirs plainly, and stand ready for whatever that honesty brings.'
        ),
        "practise": (
            'Before the next deadline, call a short group meeting with the intention to '
            'build, not accuse.\n\nYou can say: "I want this to work, so I will finish my '
            'part on time. For this to succeed, I need each of you to finish yours. Let us '
            'agree on each person\'s tasks now."\n\nWhen you give first, you make room for '
            'others to give.'
        ),
    },
    {
        "thought": (
            "My business has failed. I put in so much effort. I don't know what to do now."
        ),
        "expanded": (
            'A business can close without your effort being lost. You gave fully, and that '
            'giving was real. Its lessons are now fully in your hands.\n\nSo release this '
            'outcome instead of carrying it. Every skill, every hard lesson and the '
            'courage to begin are still with you. Be willing to begin again from that '
            'freedom.'
        ),
        "hook": (
            'This ending is life clearing the ground for something new. Your effort was '
            'never wasted, so carry its lessons forward and offer your best to what comes '
            'next!'
        ),
        "practise": (
            'Instead of replaying what went wrong, sit with a notebook, then write down the'
            ' three biggest lessons this business taught you. Read them before you plan '
            'anything new, as gifts rather than regrets. Then add the skills you gained, '
            'however small they seem. Keep the notebook where you will see it each day.\n\nAn ending honoured fully becomes the soil of every '
            'new beginning.'
        ),
    },
    {
        "thought": (
            'I failed an exam even after studying so hard.'
        ),
        "expanded": (
            'Effort is yours, and the result is not. You gave this exam your sincere work. '
            'So become a curious student of your own attempt. Was it understanding, memory '
            'or time?\n\nEvery gap you find is life refining you, not rejecting you. Be '
            'willing to learn from this result with humility, and your next attempt grows '
            'from a deeper place.'
        ),
        "hook": (
            'This result is a teacher, so study it closely. Your effort built real '
            'knowledge, so let this exam show you exactly where to grow!'
        ),
        "practise": (
            'Go through your paper, mark the three questions that cost you the most marks, '
            'then plan exactly how you will practise each gap. Meet each one as a guide '
            'rather than a judgment. Start with the first and write one sentence on what '
            'you will do differently, and keep that sentence with your notes.\n\nEvery mistake studied with humility becomes a step '
            'toward mastery.'
        ),
    },
    {
        "thought": (
            "My crush likes someone else. I can't stop thinking about it."
        ),
        "expanded": (
            'Saying yes to their choice is where your freedom begins. Affection cannot be '
            'won through comparison, and your own heart is free to choose too.\n\nLove that '
            'is free to choose is the only love worth having. You can still love deeply, '
            'enjoy friends and build a full life. Each thought you release gives that life '
            'back to you.'
        ),
        "hook": (
            'Respect their choice, and choose to enjoy your life too. Your heart is still '
            'wide open, and a whole beautiful life is waiting for your attention.'
        ),
        "practise": (
            'Each time a thought about your crush starts to run, pause and say to yourself:'
            ' "I wish them well, and I am choosing my own life." Then bring your attention '
            'back to what you were doing, without scolding yourself. Repeat it each time '
            'the thought returns, and meet each return gently.\n\nThe heart grows wider each '
            'time it lets go with grace.'
        ),
    },
    {
        "thought": (
            "Sometimes I feel I'm just not good enough."
        ),
        "expanded": (
            'That thought is a measuring habit. So stop measuring and start using what is '
            'already in your hands.\n\nLook at what is already in you, your effort, your '
            'experience and your ability to learn. You do not need to be perfect before you'
            ' take part. Be willing to discover your own gifts by using them.'
        ),
        "hook": (
            'Your gifts grow only when you start using them. Life gave them before you '
            'achieved anything, so offer them freely and watch them grow.'
        ),
        "practise": (
            'Instead of listing what you lack, write down five things you are good at, from'
            ' skills to qualities. Each morning, read the list, then offer one of those '
            'gifts to someone that day. Add one new item to the list every week, and read the whole list aloud.\n\nWhat '
            'you offer grows, and what you keep measuring only shrinks inside you.'
        ),
    },
    {
        "thought": (
            'I lied to my parents about my exam results. Now I feel guilty.'
        ),
        "expanded": (
            'Choosing to face this now is the beginning of honesty. You hid your exam '
            'results from your parents. What are you weighing about telling them?\n\nThis '
            'is your moment to set things right. Be willing to meet their response, as long '
            'as you are safe. Honesty is an offering, and what is yours is the courage to '
            'speak it.'
        ),
        "hook": (
            'Taking responsibility for a mistake takes real courage. Speak the truth now, '
            'and let your honesty begin to make things right again.'
        ),
        "practise": (
            'Choose a calm moment to tell your parents the truth, if you feel safe doing '
            'so, then listen without defending yourself.\n\nYou can say: "I hid my real '
            'marks from you. That was not right, and I am sorry. I want to make this '
            'right, and I will accept whatever follows."\n\nThe truth you speak today becomes the trust you rebuild tomorrow.'
        ),
    },
    {
        "thought": (
            'My junior got a better internship than me. I feel jealous.'
        ),
        "expanded": (
            'Their win is a window into what is possible for you too. Another person\'s '
            'success takes nothing from yours.\n\nSo turn comparison into curiosity. Their '
            'path holds lessons you can learn with humility. You already have your own '
            'strengths to offer. Let their success become your teacher, not your measure.'
        ),
        "hook": (
            'Their success shows you what is possible for you. Celebrate their opportunity,'
            ' stay excited about yours, and keep growing toward what you want!'
        ),
        "practise": (
            'Rather than comparing yourself with your junior, ask them how they prepared '
            'for the internship and which skills helped most. Then practise one of those '
            'skills in your very next application. Note one thing you already do well, write down how you would use it in that '
            'application, and bring it too.\n\nLet another person\'s success widen your possibilities, not '
            'your comparisons.'
        ),
    },
    {
        "thought": (
            'When I am pumped up with full energy to do a task but my team keeps this as '
            'the last priority or low in priority.. how do I handle it? what am I missing?'
        ),
        "expanded": (
            'Your team keeps this task low in priority, and your energy for it is full. '
            'Both are real. Their ranking rests on something they are weighing.\n\nSo ask '
            'them, with curiosity, what they are weighing. Be willing to hear their '
            'priorities before you share yours. What might they see that you cannot yet?'
        ),
        "hook": (
            'Your energy is full, and your team keeps this low. Ask what they are weighing '
            'against it, and let their answer show you what you are missing.'
        ),
        "practise": (
            'In your next conversation with the team, ask what they are weighing against '
            'this task, then listen fully without defending it. Write down each priority '
            'you hear.\n\nYou can say: "I have a lot of energy for this task. Help me see '
            'what the team is weighing, and where it fits."\n\nPriorities you understand '
            'become the ground where your energy finds its place.'
        ),
    },
]


def _fill(text: str, perspective: str | None = None) -> str:
    """Put the card length limits from config into the Markdown guide."""
    practise_min, practise_max = config.practise_words(perspective)
    values = {
        "{HOOK_MIN}": config.HOOK_MIN_WORDS,
        "{HOOK_MAX}": config.HOOK_MAX_WORDS,
        "{EXP_MIN}": config.EXPANDED_MIN_WORDS,
        "{EXP_MAX}": config.EXPANDED_MAX_WORDS,
        "{PRACTISE_MIN}": practise_min,
        "{PRACTISE_MAX}": practise_max,
    }
    for placeholder, value in values.items():
        text = text.replace(placeholder, str(value))
    return text


def language_guide() -> str:
    """The language guide for config.PROMPT_VERSION, with runtime placeholders filled."""
    version = config.PROMPT_VERSION
    if version not in LANGUAGE_FILES:
        raise ValueError(
            f"PROMPT_VERSION must be one of {', '.join(LANGUAGE_FILES)}, not {version!r}."
        )
    text = (PROMPT_DIR / LANGUAGE_FILES[version]).read_text(encoding="utf-8")
    text = text.replace("{{perspective}}", PERSPECTIVE)
    return text.replace(
        "{{user_context}}", "the person's message, sent as the next message"
    )


def _render_examples() -> str:
    blocks = []
    examples = {"v4": EXAMPLES_V4, "v5": EXAMPLES_V5}.get(config.PROMPT_VERSION, EXAMPLES)
    for number, example in enumerate(examples, start=1):
        blocks.append(
            f"### Example {number}\n"
            f'Person: "{example["thought"]}"\n'
            f"- expanded: {example['expanded']}\n"
            f"- hook: {example['hook']}\n"
            f"- practise: {example['practise']}"
        )
    return "\n\n".join(blocks)


def today_line(now: datetime) -> str:
    """e.g. 'Today is Friday, 20 November 2026.' Added per request so the date is current."""
    return f"Today is {now:%A}, {now.day} {now:%B %Y}."


def build_system_prompt(perspective: str = PERSPECTIVE) -> str:
    """Common rules plus the perspective file. The language guide and examples are
    the Willingness voice, so only that perspective gets them."""
    common = _fill((PROMPT_DIR / COMMON_FILE).read_text(encoding="utf-8"), perspective)
    if not config.CRISIS_RULES:
        common = common[: common.index("## Crisis exception")] + common[common.index("## Final check") :]
    parts = [common, _fill((PROMPT_DIR / f"{perspective}.md").read_text(encoding="utf-8"), perspective)]
    if perspective == PERSPECTIVE:
        parts += ["## Language guide", PRECEDENCE, language_guide(), "## Examples", _render_examples()]
    return "\n\n".join(parts)
