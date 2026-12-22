from datetime import datetime
from pathlib import Path

import config

PROMPT_DIR = Path(__file__).parent / "prompt"

# Each perspective adds one <name>.md file after the common rules.
# Rules shared by Willingness and Reason, joined in this order. Keep them identical for both,
# with no perspective-specific numbers, so the start of the prompt is one cacheable prefix.
# Keep Crisis and Final check as the last two.
COMMON_FILES = [
    "core.md",
    "process.md",
    "identity_voice.md",
    "voice_willingness.md",
    "card_rules.md",
    "crisis.md",
    "final_check.md",
]
# Love & Joy follows its own document, so it skips the shared process, card rules and checklist.
LOVE_JOY_FILES = ["core.md", "identity_voice.md", "crisis.md"]
PERSPECTIVE = "willingness"

LANGUAGE_FILES = {
    "v1": "language_v1.md",
    "v2": "language_v2.md",
    "v4": "language_v4.md",
    "v5": "language_v5.md",
}

# Placed above the language guide so the model knows which rules win when they clash.
PRECEDENCE = (
    "The guide below sets wording and tone only. If it conflicts with What wins when rules clash, Who you are, "
    "Crisis exception, Scope, Grounding or Card fields above, those win. Example responses inside the guide "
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
            "noticing that.\n\n"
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
# action; the closing is its own field. Hook 25-30, expanded 35-50, practise 30-49, closing 5-10 words.
EXAMPLES_V5: list[dict] = [
    {
        'thought': "My manager keeps giving me extra work while others leave on time. I want to help, but I'm getting overwhelmed.",
        'expanded': 'Saying no kindly keeps your yes to helping honest. Wanting to help is real, and help with no limit wears out the person giving it.\n\nWhen you show what you already carry, your manager can plan with the truth. So be willing to speak up before the overwhelm speaks for you.',
        # Opening: a reversal.
        'hook': 'A dependable yes is one you can keep. Give your whole heart, and say honestly what you can carry, so your best work reaches the people who need it!',
        'practise': 'The next time extra work arrives, instead of accepting it in silence, show your manager everything already on your list.\n\nYou can say: "I\'d like to take this up. Here is what I am working on. Let us decide together what comes first."\n\nRepeat this each time.',
        'closing': 'Being responsible means only making the promises you can keep.',
    },
    {
        'thought': "My 14-year-old son is always on his phone. He never starts his homework unless I remind him ten times. I'm tired of constantly pushing him.",
        'expanded': 'The harder you push, the more homework turns into your job instead of his.\n\nWhen you step back, he gets room to carry it himself. There\'ll be some messy days, and you can be willing to let them happen while he learns.',
        # Opening: the person's own action, in their nouns.
        'hook': 'Responsibility grows when you hand it over, not when you keep reminding. Loosen your hold, and give your son the chance to practise carrying it himself!',
        'practise': 'Tonight, instead of reminding him, agree on a homework routine with your son and let him choose his own reminder.\n\nYou can say: "I\'d like you to take charge of this. I\'m here if you need help."\n\nThen step back.',
        'closing': 'When you trust someone, they grow into the responsibility.',
    },
    {
        'thought': "I'm 38 and learning to drive for the first time. I feel embarrassed making mistakes, especially when younger people learn so quickly.",
        'expanded': 'A mistake at the wheel asks for attention, not embarrassment. Each one shows you exactly what to practise next.\n\nYou bring patience and care to the car that quick learners may still be finding. So let yourself look new, take each correction and laugh at the harmless ones.',
        # Opening: an invitation in an active verb.
        'hook': 'Learning to drive at 38 takes real courage, so enjoy being a beginner. Don\'t spoil it by expecting yourself to drive like an expert!',
        'practise': 'At your next lesson, instead of hiding what you find hard, choose one move you struggle with and ask your instructor to help you practise it.\n\nYou can say: "I want to get this one right. Please show me again."\n\nThen take each correction as part of learning.',
        'closing': 'Learning begins when you stop needing to look like you know.',
    },
    {
        'thought': "I don't feel connected to God anymore. Earlier I used to pray with so much devotion. Now everything feels mechanical, and I feel guilty.",
        'expanded': 'Quiet seasons belong to prayer too, and guilt does not need a place in them. Showing up without the old warmth is still showing up.\n\nWhen you come as you are, your prayer is honest, not a show. You can be willing to pray even when nothing special happens.',
        # Opening: a truth the moment reveals.
        'hook': 'Devotion was never measured by feeling. Your earlier prayer shows real depth, so meet God fully as you are today and let honesty lead you!',
        'practise': 'At your next prayer, instead of trying to recreate an earlier experience, speak to God without a fixed prayer and say what is true that day.\n\nYou can say: "Today I do not feel much, but I am here."\n\nSimply let the moment be what it is.',
        'closing': 'Devotion that expects nothing back makes every moment a gift to God.',
    },
    {
        'thought': "My friends are getting placed, but I'm still unemployed.",
        'expanded': "Your friends' offers show the way in is open. Your own way forward is still being built, one application at a time.\n\nLet someone ahead of you teach you. Ask, listen and adjust your approach. Every application you send teaches you something about the next one.",
        # Opening: one ordinary image.
        'hook': 'A door that opens for someone else shows the doors are real. Ask how they walked through it, and step toward the next opening with purpose!',
        'practise': 'The next time you hear a friend got placed, instead of comparing in silence, message them and ask how they prepared.\n\nYou can say: "Congratulations on your offer. I would love to hear how you prepared."\n\nThen use one idea in your next application.',
        'closing': "A friend's success can light the road you walk next.",
    },
    {
        'thought': "Too many things happening tomorrow. I have a job interview, my parents are visiting. I have to prepare, pick them up and cook their meals, and they will ask too many questions. I get irritated.",
        'expanded': 'A plan for tomorrow can guide you without needing every part to go right. Good enough is a real standard, and a simple meal still feeds the people you love.\n\nTheir questions aren\'t here yet. You\'re willing to prepare well, so meet each moment as it actually comes.',
        'hook': 'Not everything on a full day needs equal effort. Simplify what you can, prepare well for what matters most, and enjoy the people you love without expecting perfection!',
        'practise': 'Today, instead of carrying tomorrow alone in your head, tell your parents the plan.\n\nYou can say: "I\'m looking forward to seeing you. I have an interview, so I\'ll keep meals simple and need quiet time. After it, let\'s catch up."\n\nThen follow the plan.',
        'closing': 'A peaceful day needs your willingness, not everything your way.',
    },
    {
        'thought': "My mother and father are always fighting. They make simple things into a big fight. I feel sad and scared.",
        'expanded': 'Staying on your own side matters most when home is loud. What you need deserves care, even while the adults argue.\n\nYou can say what you wish for without choosing who\'s right. You learn that honest words can come from love.',
        'hook': "You can love both your parents without carrying their fights. What happens between them is theirs, and your own voice belongs in this home!",
        'practise': 'At the next calm moment, instead of holding it in, tell your parents what you wish for. If a fight turns physical, move somewhere safe.\n\nYou can say: "I love you both. I wish our home felt more peaceful."',
        'closing': 'You can love your parents deeply without having to fix their arguments.',
    },
    {
        'thought': "I have been training in my sport for 5 years with my coach and I have never won. I feel demotivated and keep asking why I should continue.",
        'expanded': 'Your effort belongs to you, and the result was always shared with others. Five years of training have changed your strength, focus and patience in ways a scoreboard cannot count.\n\nIt\'s worth discovering whether your sport needs a fresh reason, a different approach or a different direction.',
        # Opening: a reversal. Deeper question: "why should I continue?", not "how do I win?".
        'hook': 'Your reason for playing is bigger than any one result. Before you choose to quit or continue, rediscover what draws you to this sport and measure your progress with honest eyes!',
        'practise': 'At your next session, instead of deciding in one heavy moment, review your years in the sport with your coach. Look at your progress, the difficulties that keep returning and what still excites you about playing.\n\nThen choose one realistic change to try before you decide.',
        'closing': 'Let your reason for playing, not the scoreboard alone, guide you!',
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
        "{CLOSING_MIN}": config.CLOSING_MIN_WORDS,
        "{CLOSING_MAX}": config.CLOSING_MAX_WORDS,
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
            + (f"\n- closing: {example['closing']}" if "closing" in example else "")
        )
    return "\n\n".join(blocks)


def today_line(now: datetime) -> str:
    """e.g. 'Today is Friday, 20 November 2026.' Added per request so the date is current."""
    return f"Today is {now:%A}, {now.day} {now:%B %Y}."


TEACHING_SECTIONS = {"willingness": "Willingness"}


def teachings(perspective: str) -> str:
    """The shared choosing rules plus this perspective's section of teachings.md."""
    text = (PROMPT_DIR / "teachings.md").read_text(encoding="utf-8")
    rules = text.split("\n## ")[0]
    section = text.split(f"\n## {TEACHING_SECTIONS[perspective]}\n")[1].split("\n## ")[0]
    return f"{rules.strip()}\n\n{section.strip()}"


def build_system_prompt(perspective: str = PERSPECTIVE) -> str:
    """Common rules plus the perspective file. The language guide and examples are
    the Willingness voice, so only that perspective gets them."""
    names = LOVE_JOY_FILES if perspective == "love_joy" else COMMON_FILES
    if not config.CRISIS_RULES:
        names = [name for name in names if name != "crisis.md"]
    common = _fill(
        "\n\n".join((PROMPT_DIR / name).read_text(encoding="utf-8").strip() for name in names),
        perspective,
    )
    own = _fill((PROMPT_DIR / f"{perspective}.md").read_text(encoding="utf-8"), perspective)
    if perspective in TEACHING_SECTIONS:
        own = own.replace("{TEACHINGS}", teachings(perspective))
    parts = [common, own]
    if perspective == "love_joy":
        voice = (PROMPT_DIR / "language_love_joy.md").read_text(encoding="utf-8").strip()
        parts.append(_fill(voice, perspective))
    if perspective == PERSPECTIVE:
        parts += ["## Language guide", PRECEDENCE, language_guide(), "## Examples", _render_examples()]
    return "\n\n".join(parts)
