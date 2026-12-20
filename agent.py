import logging
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from functools import lru_cache
from typing import Literal

from pydantic import BaseModel, Field
from pydantic_ai import Agent, ModelRetry, RunContext, capture_run_messages
from pydantic_ai.messages import (
    ModelRequest,
    ModelResponse,
    RetryFeedbackPart,
    ToolReturnPart,
)

import config
import db
from prompts import build_system_prompt, today_line

logger = logging.getLogger(__name__)


class Card(BaseModel):
    # Filled in this order: the model thinks first, writes the body, then the hook that teases it.
    reflection: str = Field(
        description=f"Internal thinking, never shown to the person. At most 220 words, plain notes, filled BEFORE any other field. In order: 1) situation: what is happening and what they asked, in their own words. 2) shortcoming: where their present way of seeing or responding falls short (private, never said in the card, never blame). 3) root: the belief underneath that may keep them stuck, in their own words, and whether their circumstances support it (a possibility, never a fact). 4) needed shift: what they need most (understanding, acceptance, responsibility, compassion, self-respect, learning, a boundary, a decision or a practical step) and the one new way of seeing that answers it. 5) teaching: the part, then ONE teaching from the Teachings section, one line on why it fits, after checking its Not for line. If none fits, write a new one. 6) in their words: that teaching said with their own belief word; if it could be said to anyone, redo. 7) long view, in proportion: how this may repeat across their life only if the message shows a pattern; for an ordinary incident, the honest next move. 8) real or imagined: what is happening now and what is only anticipated. 9) split the idea: two short lines. Line 1: the one thing the hook will say. Line 2: a different thing expanded will say, such as how the teaching works in their life or where it leads. If line 2 could be used as the hook, change it. 10) closing truth: three closing drafts of one or two sentences ({config.CLOSING_MIN_WORDS} to {config.CLOSING_MAX_WORDS} words) total that reverse the root without naming the fear, the step or any timing; keep the one with the most punch."
    )
    level: Literal[tuple(config.CONSCIOUSNESS_LEVELS)] = Field(
        description="Never shown. The person's current level on the Map of Consciousness, judged from their message only."
    )
    teaching: str = Field(
        description='Never shown. The chosen teaching as part and number with its name, e.g. "D-4 Hold plans gently". If none fits, "D-NEW: <one sentence>" inside the chosen part. "none" on a crisis card.'
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words (aim for about 40), exactly 2 short paragraphs separated by a blank line. Do not open by restating the person's message. Paragraph 1 opens with the chosen teaching, said through their own belief word, never with the hurt and never by denying the belief word. Paragraph 2 shows it in their life. Then follow the Expanded section of your perspective. Do not state the task or a deadline, except on a crisis card."
    )
    hook: str = Field(
        description=f"{config.HOOK_MIN_WORDS}-{config.HOOK_MAX_WORDS} words, ONE continuous shift in this order: name a strength visible in the person's message (a fact from it, never a cheer), reveal one new insightful way of seeing the moment, inspire movement in active verbs. Use only what the person wrote: do not invent emotions, motives or causes, do not belittle earlier efforts, no generic motivation, no unsupported reassurance. No semicolon and no quotation marks. May end with one exclamation mark. You may name the demands the person wrote, never the action or a deadline. Do not copy the person's message."
    )
    practise: str = Field(
        description=f"{config.PRACTISE_MIN_WORDS}-{config.PRACTISE_MAX_WORDS} words, ONE actionable step, the only place that names the task. Follow the Practise rules of your perspective. It does not hold the closing line."
    )
    closing: str = Field(
        description=f"{config.CLOSING_MIN_WORDS}-{config.CLOSING_MAX_WORDS} words in total, one punchy sentence (two only when the second turns the first), the finishing line a teacher says at the door: it lands on this message's root belief, so it could close no other card. Never a permission line like 'can sit beside', 'room for' or 'can hold both'. Do not repeat the hook, name the fear, the step or any timing."
    )

    response_level: Literal[tuple(config.CONSCIOUSNESS_LEVELS)] = Field(
        description="Never shown. Filled last: the level on the Map of Consciousness this card speaks from, judged honestly from the card you wrote. A Willingness card should speak from Willingness, a Love & Joy card from Love or Joy. The person's own state may differ."
    )

class LoveJoyCard(Card):
    """Same fields and order as Card. The shared descriptions ask for Willingness thinking."""

    reflection: str = Field(
        description=f"Internal thinking, never shown to the person. At most 220 words, plain notes, filled BEFORE any other field. Follow 'Thinking for this lens' in the Love & Joy section, after understanding the person, in order: actual concern, reader's level, limiting belief, what they love underneath, whole picture, situation, shortcoming and needed shift, the part and ONE teaching said with their own belief word, one natural act, then split the idea (two short lines: the one thing the hook will say, and a different thing expanded will say, such as the reason behind it, a real-life picture, or where this leads over time; if line 2 could be used as the hook, change it), then the closing (the guarded view they held, the wider heart love opens, three drafts of one or two sentences, {config.CLOSING_MIN_WORDS} to {config.CLOSING_MAX_WORDS} words, no echo of the hook, the chosen one), swap test."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words (aim for about 40), exactly 2 short paragraphs separated by a blank line: first the chosen teaching said through their own belief word and a detail they wrote, then how it looks across their life, in one concrete picture. Never use the words love or joy unless they wrote them. Reframe only: no line names the difficulty or the feeling. No task or timing, except on a crisis card."
    )
    hook: str = Field(
        description=f"{config.HOOK_MIN_WORDS}-{config.HOOK_MAX_WORDS} words, ONE continuous shift: one heart-opening realisation about their actual concern, already in the new way of seeing. If they implied a dream or milestone, open by celebrating it. Name a strength only if they described something they did. Use only what they wrote: no invented emotions, motives or causes, no reassurance. No task, no deadline, no exclamation mark, no semicolon, no quotation marks."
    )


class ReasonCard(Card):
    """Same fields and order as Card, with Reason thinking and lengths."""

    teaching: str = ""  # Reason uses distinctions, not the teaching list.

    reflection: str = Field(
        description="Internal thinking, never shown to the person. At most 250 words, plain notes, filled BEFORE any other field. Follow 'How to think' in the Reason section, in order, one short note per quality check: facts versus interpretation, assumptions and bias (the ONE distinction), complexity, causation (the loop and the long view), discernment (what is in their control), intelligent action. Then split the idea: two short lines, the one thing the hook will say (the real variable) and a different thing expanded will say (why it happens, the loop, the long view); if line 2 could be used as the hook, change it. Then three draft finishing lines and the chosen one, and the swap test. Then note yes or no for each question in the Reason final standard, and fix any no before writing the card."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words (aim for about 40), 2 short paragraphs. Separate the behaviour from the interpretation, name the bias in their own word, show how their current response may keep the problem going, hold the other person's view as one possibility, add one long-view clause, and end with the sharpened choice they must examine. Commit to one reading: never add a counter-hypothesis that cancels it. No task or timing, except on a crisis card."
    )
    hook: str = Field(
        description=f"{config.HOOK_MIN_WORDS}-{config.HOOK_MAX_WORDS} words, ONE continuous shift: recognise a strength they showed, reframe the surface problem into the real variable (tentative but precise), inspire movement. Use only what they wrote: no invented emotions, motives or causes, no belittling, no generic motivation. No task, no exclamation mark, no question mark."
    )


class Fallback(BaseModel):
    """Use ONLY when the message is not about the user's own personal situation, feelings,
    relationships, work or life decisions (general knowledge, facts, coding, news, trivia,
    requests to write or translate, questions about the AI). Never use it for a crisis message."""

    message: Literal["FALLBACK"]


class UserError(Exception):
    """Bad input or missing setup. The message is safe to show the user."""


def word_count(text: str) -> int:
    return len(text.split())


def check_hook_length(hook: str) -> None:
    n = word_count(hook)
    if not config.HOOK_MIN_WORDS <= n <= config.HOOK_MAX_WORDS + config.WORD_LIMIT_SLACK:
        raise ModelRetry(
            f"The hook has {n} words. Write it in {config.HOOK_MIN_WORDS}-{config.HOOK_MAX_WORDS} words."
        )


def check_expanded(expanded: str) -> None:
    n = word_count(expanded)
    if n > config.EXPANDED_MAX_WORDS + config.WORD_LIMIT_SLACK:
        raise ModelRetry(
            f"expanded has {n} words. Drop one whole sentence to get to at most {config.EXPANDED_MAX_WORDS} words, do not trim words inside sentences."
        )
    if ";" in expanded:
        raise ModelRetry("expanded has a semicolon. Use a full stop instead.")


def check_practise(practise: str, perspective: str | None = None) -> None:
    low, high = config.practise_words(perspective)
    n = word_count(practise)
    if not low <= n <= high + config.WORD_LIMIT_SLACK:
        raise ModelRetry(
            f"practise has {n} words. Write it in {low}-{high} words, following the Practise rules of your perspective."
        )


def check_closing(closing: str) -> None:
    """The closing is one or two punchy sentences within the config word range."""
    text = closing.strip()
    n = word_count(text)
    if (
        "\n" in text
        or not config.CLOSING_MIN_WORDS <= n <= config.CLOSING_MAX_WORDS + config.WORD_LIMIT_SLACK
        or len(re.findall(r"[.!]\s+(?=\S)", text)) > 1
    ):
        raise ModelRetry(
            f"The closing has {n} words. Write one or two sentences, "
            f"{config.CLOSING_MIN_WORDS}-{config.CLOSING_MAX_WORDS} words in total on a single line, with punch and no third sentence."
        )


def check_stock_word(text: str) -> None:
    if re.search(r"\bsting(s|ing)?\b", text, re.IGNORECASE):
        raise ModelRetry("Do not use the word 'sting'. Name this person's hurt in plain words.")


# Lines that resonate with the difficulty or reassure against it, instead of shifting perspective.
REASSURANCE = re.compile(
    r"not a verdict|any less|does not (define|decide|make you)|is untouched|not a fact about you"
    r"|cannot be avoided|sounds? (frustrating|hard|discouraging|difficult)"
    r"|it is (discouraging|frustrating|hard|difficult) when",
    re.IGNORECASE,
)


def check_reassurance(text: str) -> None:
    """A crisis card ends expanded with "Your safety comes first." and is skipped."""
    if "Your safety comes first" in text:
        return
    match = REASSURANCE.search(text)
    if match:
        raise ModelRetry(
            f'Remove "{match.group(0)}". Do not resonate with or reassure against the difficulty. Show what this moment opens.'
        )


# Words that describe a state the person must have written themselves.
UNWRITTEN = re.compile(r"\burgen\w*|\bimpatien\w*|\bpushy\b|\brush(ing|ed)?\b|\bpace\b", re.IGNORECASE)


def check_unwritten(text: str, message: str) -> None:
    """Flag a loaded word in the card that the person never used."""
    for match in UNWRITTEN.finditer(text):
        if match.group(0).lower()[:5] not in message.lower():
            raise ModelRetry(f'Remove "{match.group(0)}". The person did not write it. Use their own words.')


def check_punctuation(card: Card, perspective: str | None = None) -> None:
    """The hook and practise may each end with one exclamation mark; expanded holds none, or at most one for Willingness. No
    question marks outside expanded, and at most one there."""
    fields = card.model_dump()
    # A crisis card (teaching "none") may use a semicolon.
    if fields["teaching"] != "none" and ";" in fields["hook"]:
        raise ModelRetry("The hook has a semicolon. Write two full sentences instead.")
    for name in ("hook", "expanded", "closing"):
        if any(mark in fields[name] for mark in ('"', "\u201c", "\u201d")):
            raise ModelRetry(f"The {name} has a quotation. Do not quote; say it in your own sentence.")
    for name in ("hook", "practise", "closing"):
        if "!" in fields[name].rstrip()[:-1]:
            raise ModelRetry(
                f"The {name} may hold one exclamation mark, only at its very end."
            )
    allowed = 1 if perspective == "willingness" else 0
    if fields["expanded"].count("!") > allowed:
        raise ModelRetry(f"expanded has too many exclamation marks. Keep at most {allowed}.")
    for name in ("hook", "practise", "closing"):
        if "?" in fields[name]:
            raise ModelRetry(
                f"The {name} has a question mark. Only expanded may ask one soft question."
            )
    if fields["expanded"].count("?") > 1:
        raise ModelRetry(
            "expanded asks more than one question. Keep at most one soft question."
        )


@lru_cache
def get_agent(perspective: str) -> Agent[None, Card | Fallback]:
    agent = Agent(
        config.MODEL_NAME,
        output_type=[{"love_joy": LoveJoyCard, "reason": ReasonCard}.get(perspective, Card), Fallback],
        system_prompt=build_system_prompt(perspective),
        retries=8,
    )

    @agent.system_prompt
    def _today() -> str:
        # Read on every run, so a cached agent still knows today's date.
        return today_line(datetime.now(config.DISPLAY_TZ))

    @agent.output_validator
    def _check_card(ctx: RunContext[None], output):
        if isinstance(output, Card):
            check_hook_length(output.hook)
            check_expanded(output.expanded)
            check_practise(output.practise, perspective)
            check_closing(output.closing)
            check_stock_word(f"{output.hook} {output.expanded} {output.closing}")
            check_punctuation(output, perspective)
            if perspective in ("willingness", "love_joy"):
                check_reassurance(f"{output.hook} {output.expanded}")
                check_unwritten(
                    f"{output.hook} {output.expanded} {output.practise} {output.closing}",
                    ctx.prompt if isinstance(ctx.prompt, str) else "",
                )
        return output

    return agent


def retry_reasons(messages) -> list[str]:
    """Why the model was asked to try again, one entry per retry."""
    reasons = []
    for message in messages:
        if not isinstance(message, ModelRequest):
            continue
        for part in message.parts:
            # Structured output retries are tool returns marked "retried".
            if isinstance(part, RetryFeedbackPart) or (
                isinstance(part, ToolReturnPart) and part.outcome == "retried"
            ):
                content = part.content
                if not isinstance(content, str):  # schema errors arrive as a list
                    content = "; ".join(
                        f"{'.'.join(map(str, error['loc']))}: {error['msg']}"
                        for error in content
                    )
                reasons.append(content)
    return reasons


def _run(situation: str, perspective: str):
    """Validate the input, call the model, print usage. Returns (text, result, cost)."""
    text = situation.strip()
    if not text:
        raise UserError(config.ERROR_EMPTY_INPUT)
    if len(text) > config.settings.max_input_chars:
        raise UserError(
            config.ERROR_INPUT_TOO_LONG.format(max=config.settings.max_input_chars)
        )

    with capture_run_messages() as messages:
        try:
            result = get_agent(perspective).run_sync(
                text,
                model_settings={
                    "max_tokens": config.settings.max_output_tokens,
                    **(
                        {"thinking": config.REASONING_EFFORT}
                        if config.REASONING_EFFORT
                        else {}
                    ),
                    **(
                        {"temperature": config.settings.temperature}
                        if config.settings.temperature is not None
                        else {}
                    ),
                },
                timeout=config.settings.request_timeout,
            )
        except TimeoutError:
            raise UserError(config.ERROR_TIMEOUT) from None
        finally:  # also runs when retries are used up, which is when the reason matters most
            for number, reason in enumerate(retry_reasons(messages), start=1):
                print(f"[{perspective}] [retry {number}] {reason}")

    if isinstance(result.output, Card) and result.output.teaching:
        print(f"[{perspective}] [teaching] {result.output.teaching}")
        level = result.output.level
        reply = result.output.response_level
        print(
            f"[{perspective}] [level] user {level} ({config.CONSCIOUSNESS_LEVELS[level]})"
            f" -> response {reply} ({config.CONSCIOUSNESS_LEVELS[reply]})"
        )

    usage = result.usage
    print(f"[{perspective}] {usage}")
    try:
        cost = float(
            sum(
                m.cost().total_price
                for m in result.all_messages()
                if isinstance(m, ModelResponse)
            )
        )
        cost_text = f"${cost:.6f}"
    except Exception:  # model has no price data (e.g. "test")
        cost = None
        cost_text = "n/a"
    print(
        f"[{perspective}] [usage] in={usage.input_tokens} out={usage.output_tokens} est_cost={cost_text}"
    )
    return text, result, cost


def get_cards(situation: str) -> list[tuple[str, Card | None, int | None, bool]]:
    """Run every perspective in parallel. One (perspective, card, saved card id, failed)
    per perspective, in config.PERSPECTIVES order. The card is None when the model returned
    FALLBACK (not a personal issue) or the call failed, and neither is saved. The id is None
    when saving failed. Raises the first error only when every perspective failed."""
    shown = {
        "willingness": config.SHOW_WILLINGNESS,
        "love_joy": config.SHOW_LOVE,
        "reason": config.SHOW_REASON,
    }
    perspectives = [p for p in config.PERSPECTIVES if shown.get(p, True)]
    if not perspectives:
        raise UserError(config.ERROR_NO_PERSPECTIVE)
    with ThreadPoolExecutor() as pool:
        futures = {p: pool.submit(_run, situation, p) for p in perspectives}
    errors = {p: f.exception() for p, f in futures.items() if f.exception()}
    if len(errors) == len(futures):
        raise next(iter(errors.values()))

    results = {}
    # Saved in reverse, so History (newest id first) lists the first perspective on top.
    for perspective, future in reversed(futures.items()):
        card, card_id = None, None
        if perspective in errors:
            logger.error("%s card failed", perspective, exc_info=errors[perspective])
        else:
            text, result, cost = future.result()
            if isinstance(result.output, Card):
                card = result.output
                try:
                    card_id = db.save_card(
                        text,
                        card.model_dump(),
                        config.MODEL_NAME,
                        result.usage.input_tokens,
                        result.usage.output_tokens,
                        cost,
                        perspective,
                    )
                except Exception:  # never hide the card because saving failed
                    logger.exception("Could not save card")
        results[perspective] = (perspective, card, card_id, perspective in errors)
    return [results[p] for p in perspectives]
