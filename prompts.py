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
PERSPECTIVE = "willingness"

LANGUAGE_FILES = {
    "v5": "language_v5.md",
}

# Placed above the language guide so the model knows which rules win when they clash.
PRECEDENCE = (
    "The guide below sets wording and tone only. If it conflicts with What wins when rules clash, Who you are, "
    "Crisis exception, Scope, Grounding or Card fields above, those win."
)

EXAMPLES_V5: list[dict] = [
    {
        'thought': "My manager keeps giving me extra work while others leave on time. I want to help, but I'm getting overwhelmed.",
        'expanded': 'Saying no kindly is how your yes stays honest. Help with no limit soon wears out the helper.\n\nNotice how much rests on being seen as willing. Your manager can only plan with what is visible.',
        # Opening: a reversal.
        'hook': 'A dependable yes is one you can truly keep, week after week. Give your whole heart, and let your real limits be part of it.',
        'practise': 'The next time extra work arrives, instead of accepting it in silence, show your manager everything already on your list.\n\nYou can say: "I\'d like to take this up. Here is what I am working on. Let us decide together what comes first."\n\nRepeat this each time.',
        'closing': 'Honesty today protects every promise you make tomorrow.',
    },
    {
        'thought': "My 14-year-old son is always on his phone. He never starts his homework unless I remind him ten times. I'm tired of constantly pushing him.",
        'expanded': 'The harder you push, the more homework becomes yours. Watch how your reminder often arrives before his own.\n\nHe learns by holding what is truly his own. Some messy days are part of how he grows.',
        # Opening: the person's own action, in their nouns.
        'hook': 'Responsibility grows when you hand it over, not when you keep reminding. Loosen your hold, and give your son the chance to practise carrying it himself.',
        'practise': 'Tonight, instead of reminding him, agree on a homework routine together. Let your son choose his own reminder.\n\nYou can say: "I\'d like you to take charge of this. I\'m here if you need help."\n\nThen step back.',
        'closing': 'Trust often has to come before anyone is ready for it.',
    },
    {
        'thought': "I'm 38 and learning to drive for the first time. I feel embarrassed making mistakes, especially when younger people learn so quickly.",
        'expanded': 'A driving mistake asks only for your attention. See how quickly you measure yourself against younger learners.\n\nYou offer the wheel patience that took years to build. So welcome each correction and laugh at harmless slips.',
        # Opening: an invitation in an active verb.
        'hook': 'Learning to drive at 38 takes real courage, so enjoy being a beginner. Don\'t spoil it by expecting yourself to drive like an expert.',
        'practise': 'At your next lesson, instead of hiding what you find hard, name one move you struggle with. Ask your instructor to help you practise it.\n\nYou can say: "I want to get this one right. Please show me again."\n\nThen take each correction as part of learning.',
        'closing': 'Learning begins when you stop needing to look like you know.',
    },
    {
        'thought': "I don't feel connected to God anymore. Earlier I used to pray with so much devotion. Now everything feels mechanical, and I feel guilty.",
        'expanded': 'Quiet seasons belong to prayer, and guilt can rest. See how tightly you are holding on to earlier prayer.\n\nWhen you come as you are, nothing is staged. Showing up without the old warmth still counts fully. You can be willing to pray through ordinary days.',
        # Opening: a truth the moment reveals.
        'hook': 'Devotion can run deep even on days that bring little feeling. Meet God fully as you are today, and let honesty lead you.',
        'practise': 'At your next prayer, instead of reaching for an earlier experience, speak to God in your own words. Say what is true that day.\n\nYou can say: "Today I do not feel much, but I am here."\n\nThen let the moment be.',
        'closing': 'What is offered honestly is never offered in vain.',
    },
    {
        'thought': "My friends are getting placed, but I'm still unemployed.",
        'expanded': 'Each placement around you shows employers are still choosing. Catch how quickly their news becomes a measure of you.\n\nPeople ahead of you have lessons worth asking for. Listen, learn and let each attempt sharpen the next.',
        # Opening: one ordinary image.
        'hook': 'A door that opens for someone else shows the doors are real. Let their path teach you, and step toward the next opening with purpose.',
        'practise': 'The next time you hear a friend got placed, instead of comparing in silence, message them. Ask how they prepared.\n\nYou can say: "Congratulations on your offer. I would love to hear how you prepared."\n\nThen use one idea in your next application.',
        'closing': "Someone else's success can light the way for yours.",
    },
    {
        'thought': "Exams start on Monday, my cousin's wedding is this weekend, and my mother expects me to help with everything. I feel pulled apart.",
        'expanded': 'A full week lightens when each duty has a size. Watch whether helping has come to mean doing everything.\n\nA clear offer lets your family plan around you. Your study hours are as real as any wedding task.',
        'hook': 'Not everything in a busy week needs the same effort. Choose what gets your whole heart, and give it without chasing perfection.',
        'practise': 'Tonight, instead of agreeing to every task, choose two wedding jobs you can do well and tell your mother.\n\nYou can say: "I want to help with the wedding. I\'ll take these two jobs. I need the evenings for my exams."',
        'closing': 'Wholehearted help in one place beats tired help everywhere.',
    },
    {
        'thought': 'My two closest friends have stopped talking and both want me to take their side. I feel stuck and anxious.',
        'expanded': 'Loyalty never asks you to judge who is right. See whether keeping both happy has become your job.\n\nThe repair between them belongs to the two friends. You are free to offer each one honest kindness.',
        'hook': 'You can care for two people without carrying their quarrel. What sits between them is theirs, and your friendship with each stays yours to shape.',
        'practise': 'The next time a friend asks you to take a side, instead of listening on, say where you stand.\n\nYou can say: "I care about you both. I won\'t choose between you. I\'m happy to spend time with each of you."',
        'closing': 'A friend who takes no side keeps a door open.',
    },
    {
        'thought': "I have been training in my sport for 5 years with my coach and I have never won. I feel demotivated and keep asking why I should continue.",
        'expanded': 'Effort belongs to you, while outcomes are shared with others. Notice whether winning has quietly become the whole point.\n\nFive years give you plenty to learn from. A new purpose, method or direction deserves a chance.',
        # Opening: a reversal. Deeper question: "why should I continue?", not "how do I win?".
        'hook': 'A reason for playing is bigger than any one result on the day. Before you decide, rediscover what draws you in and look honestly.',
        'practise': 'At your next session, instead of deciding in one heavy moment, review these years with your coach. Look at your progress, the difficulties that keep returning and what still excites you about playing.\n\nThen choose one realistic change to try before you decide.',
        'closing': 'What you give your full heart to stays part of you.',
    },
]


def _fill(text: str, perspective: str | None = None) -> str:
    """Put the card length limits from config into the Markdown guide."""
    practise_min, practise_max = config.practise_words(perspective)
    closing_min, closing_max = config.closing_words(perspective)
    values = {
        "{HOOK_MIN}": config.HOOK_MIN_WORDS,
        "{HOOK_MAX}": config.HOOK_MAX_WORDS,
        "{EXP_MIN}": config.EXPANDED_MIN_WORDS,
        "{EXP_MAX}": config.EXPANDED_MAX_WORDS,
        "{PRACTISE_MIN}": practise_min,
        "{PRACTISE_MAX}": practise_max,
        "{CLOSING_MIN}": closing_min,
        "{CLOSING_MAX}": closing_max,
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
    for number, example in enumerate(EXAMPLES_V5, start=1):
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
    """The usage lines plus this perspective's section of teachings.md."""
    text = (PROMPT_DIR / "teachings.md").read_text(encoding="utf-8")
    rules = text.split("\n## ")[0]
    section = text.split(f"\n## {TEACHING_SECTIONS[perspective]}\n")[1].split("\n## ")[0]
    return f"{rules.strip()}\n\n{section.strip()}"


def build_system_prompt(perspective: str = PERSPECTIVE) -> str:
    """Common rules plus the perspective file. The language guide and examples are
    Willingness only. Love & Joy is the client's text in love_joy.md, unchanged."""
    if perspective == "love_joy":
        return (PROMPT_DIR / "love_joy.md").read_text(encoding="utf-8")
    names = COMMON_FILES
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
    if perspective == PERSPECTIVE:
        parts += ["## Language guide", PRECEDENCE, language_guide(), "## Examples", _render_examples()]
    return "\n\n".join(parts)
