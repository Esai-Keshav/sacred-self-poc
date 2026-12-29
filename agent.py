import logging
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from functools import lru_cache
from typing import Literal

from pydantic import BaseModel, Field, field_validator
from pydantic_ai import Agent, ModelRetry, RunContext, capture_run_messages
from pydantic_ai.messages import (
    ModelRequest,
    ModelResponse,
    RetryFeedbackPart,
    ToolReturnPart,
)

import config
import db
from prompts import PROMPT_DIR, build_system_prompt, today_line

logger = logging.getLogger(__name__)


class Card(BaseModel):
    # Filled in this order: the model thinks first, writes the body, then the hook that teases it.
    reflection: str = Field(
        description="The plan for the card. Always write it in full, because the card is built from it. Six short labelled lines, at most 220 words, as in 'Think first': Reality, Beneath (a number or none), Teaching (a number or NEW), Shift (From ... to ...), Willingness, Action. The person does not see it."
    )
    teaching: str = Field(
        description='Never shown. The number and name of the chosen teaching, e.g. "4 Hold plans gently". If none fits, "NEW: <one sentence>". "none" on a crisis card.'
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. As 'expanded' in Write the card: the shift shown in their own story, then their willing part."
    )
    hook: str = Field(
        description=f"{config.HOOK_MIN_WORDS}-{config.HOOK_MAX_WORDS} words. As 'hook' in Write the card."
    )
    practise: str = Field(
        description=f"{config.PRACTISE_MIN_WORDS}-{config.PRACTISE_MAX_WORDS} words, ONE actionable step, the only place that names the task. As 'practise' in Write the card. It does not hold the closing line."
    )
    closing: str = Field(
        description=f"{config.CLOSING_MIN_WORDS}-{config.CLOSING_MAX_WORDS} words. As 'closing' in Write the card."
    )


# class LoveJoyCard(BaseModel):
#     """The Love & Joy card helps the person discover a more expansive way of experiencing the same situation. It recognises overlooked goodness, dissolves separation, reveals the possibilities of unconditional love and discovers what can genuinely be appreciated, nurtured or celebrated, even before the problem is resolved."""


#     # Filled in this order: the hook makes the discovery, then expanded builds on it.
#     hook: str = Field(
#         description=f"{config.hook_words('love_joy')[0]}-{config.hook_words('love_joy')[1]} words. The Hook: turn the trouble around and show the love already present in it. Start with one short sentence in everyday words, as you would say it to a friend, such as 'Your child is longing for you.' Choose its direction: when someone is calling, demanding, complaining or reacting towards the person, say what that someone longs for from them, so the person discovers they are wanted, needed or loved. Do not tell the person that they care; they already know. When nobody is reaching for them, or in grief, find the love in what they have given, kept, returned to or shared. The test: say something true about their situation that they have not noticed. If they already know it, or it only answers their hurt, it is not the hook. Use only what they wrote, and say 'perhaps' for anything else. Then one or two sentences that make that love beautiful, using a detail from their own facts. Do not describe it from outside with phrases like 'reveals', 'speaks of', 'shows how much' or 'connection'. No limits, needs, advice, sympathy or summary of the problem. In grief, name the love in the bond, never beauty in the loss. In abuse or danger, say plainly that they deserve safety and it is not their fault."
#     )
#     expanded: str = Field(
#         description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. The Detailed Explanation: stay with the love the hook revealed and let the person feel it. Show it alive in this situation through one concrete picture from their own facts, then what there is to cherish or enjoy in it now, while nothing is solved. Every sentence deepens that love. Do not return to the hurt, explain feelings, reassure, advise, or balance it with the person's own needs. Never state another person's motive as fact, but say 'may' or 'perhaps' only once. In grief, stay tenderly with the bond and never force joy. Do not repeat the hook. In abuse or danger, give safety guidance instead, and end with 'Your safety comes first.'"
#     )
#     practise: str = Field(
#         description=f"Under {config.practise_words('love_joy')[1] + 1} words. The Actionable Step: a way of living the discovered love at a natural moment, not a way of managing the difficulty."
#     )
#     closing: str = Field(
#         description=f"Under {config.closing_words('love_joy')[1] + 1} words. The Finishing Line: one memorable sentence, a truth about love that grows from the discovery."
#     )
# Needs: from pydantic import BaseModel, Field, field_validator
THINK_FIRST = "Always write this in full, because the card is built from it. As '{}' in section 4. In danger, as section 6 defines it, write only 'Safety first'."


class LoveJoyCard(BaseModel):
    """The Love & Joy card shows the person what is really here in their own situation, and the joy already within it."""

    # The writing rules live in sections 4 to 6 of the prompt. Here: field order, word limits and safety only.
    # Written first; the card is built from them. exclude=True keeps them out of model_dump() and model_dump_json().
    experience: str = Field(exclude=True, description=THINK_FIRST.format("experience"))
    hidden: str = Field(exclude=True, description=THINK_FIRST.format("hidden"))
    asking: str = Field(exclude=True, description=THINK_FIRST.format("asking"))
    deeper: str = Field(exclude=True, description=THINK_FIRST.format("deeper"))

    # The card the person sees.
    hook: str = Field(
        description=f"{config.hook_words('love_joy')[0]}-{config.hook_words('love_joy')[1]} words. From 'deeper'."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. From 'deeper' and 'hidden'."
    )
    practise: str = Field(
        description=f"{config.practise_words('love_joy')[0]}-{config.practise_words('love_joy')[1]} words. Do not ask the person a question unless their safety is unclear."
    )
    closing: str = Field(
        description=f"{config.closing_words('love_joy')[0]}-{config.closing_words('love_joy')[1]} words, one sentence, a new way of seeing."
    )


CARDS = (Card, LoveJoyCard)


class CorrectedCard(BaseModel):
    """The second Love & Joy call. The fields are explained in section 3 of love_joy_correct.md."""

    missed: str
    meaning: str
    hook: str = Field(
        description=f"{config.hook_words('love_joy')[0]}-{config.hook_words('love_joy')[1]} words."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words."
    )
    practise: str = Field(
        description=f"25 to {config.practise_words('love_joy')[1] - 4} words, full sentences."
    )
    closing: str = Field(
        description=f"Under {config.closing_words('love_joy')[1] + 1} words, one sentence."
    )


def is_crisis(card) -> bool:
    """Love & Joy has no teaching field, so its crisis card is known by the safety line, in any field."""
    if isinstance(card, LoveJoyCard):
        return any(
            "your safety comes first" in text.lower()
            for text in card.model_dump().values()
        )
    return card.teaching == "none"


class Fallback(BaseModel):
    """Use ONLY when the message is not about the user's own personal situation, feelings,
    relationships, work or life decisions (general knowledge, facts, coding, news, trivia,
    requests to write or translate, questions about the AI). Never use it for a crisis message."""

    message: Literal["FALLBACK"]


class UserError(Exception):
    """Bad input or missing setup. The message is safe to show the user."""


def word_count(text: str) -> int:
    return len(text.split())


def check_hook_length(hook: str, perspective: str | None = None) -> None:
    low, high = config.hook_words(perspective)
    n = word_count(hook)
    if not low <= n <= high + config.WORD_LIMIT_SLACK:
        raise ModelRetry(f"The hook has {n} words. Write it in {low}-{high} words.")


def check_expanded(expanded: str, perspective: str | None = None) -> None:
    n = word_count(expanded)
    if n > config.EXPANDED_MAX_WORDS + config.WORD_LIMIT_SLACK:
        raise ModelRetry(
            f"expanded has {n} words. Drop one whole sentence to get to at most {config.EXPANDED_MAX_WORDS} words, do not trim words inside sentences."
        )
    if ";" in expanded and perspective != "love_joy":
        raise ModelRetry("expanded has a semicolon. Use a full stop instead.")


def check_practise(practise: str, perspective: str | None = None) -> None:
    low, high = config.practise_words(perspective)
    n = word_count(practise)
    if not low <= n <= high + config.word_slack(perspective):
        raise ModelRetry(f"practise has {n} words. Write it in {low}-{high} words.")


def check_closing(closing: str, perspective: str | None = None) -> None:
    """The closing is one or two punchy sentences within the config word range."""
    low, high = config.closing_words(perspective)
    text = closing.strip()
    n = word_count(text)
    if (
        "\n" in text
        or not low <= n <= high + config.word_slack(perspective)
        or len(re.findall(r"[.!]\s+(?=\S)", text)) > 1
    ):
        raise ModelRetry(
            f"The closing has {n} words. Write one or two sentences, "
            f"{low}-{high} words in total on a single line, with punch and no third sentence."
        )


def check_dash(card: Card | LoveJoyCard) -> None:
    if any(dash in text for text in card.model_dump().values() for dash in ("\u2014", " \u2013 ")):
        raise ModelRetry("Do not use a dash. Write full sentences.")


def check_stock_word(text: str) -> None:
    if re.search(r"\bsting(s|ing)?\b", text, re.IGNORECASE):
        raise ModelRetry(
            "Do not use the word 'sting'. Name this person's hurt in plain words."
        )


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
UNWRITTEN = re.compile(
    r"\burgen\w*|\bimpatien\w*|\bpushy\b|\brush(ing|ed)?\b|\bpace\b", re.IGNORECASE
)


def check_unwritten(text: str, message: str) -> None:
    """Flag a loaded word in the card that the person never used."""
    for match in UNWRITTEN.finditer(text):
        if match.group(0).lower()[:5] not in message.lower():
            raise ModelRetry(
                f'Remove "{match.group(0)}". The person did not write it. Use their own words.'
            )


PLAN_STEPS = ("Reality", "Beneath", "Teaching", "Shift", "Willingness", "Action")


def check_plan(reflection: str) -> None:
    """The card is built from the plan, and some models skip it ("Not provided.")."""
    missing = [
        step for step in PLAN_STEPS if f"{step}:" not in reflection.replace("*", "")
    ]
    if missing:
        raise ModelRetry(
            f"The reflection is missing: {', '.join(missing)}. Write the whole plan as in 'Think first', "
            "one labelled line per step, then build the card again from it."
        )


# A length of time in the practise, such as "ten-minute" or "2 days".
TIMEFRAME = re.compile(
    r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty|thirty)"
    r"[- ](minute|hour|day|week|month)s?\b",
    re.IGNORECASE,
)


def check_timeframe(practise: str, message: str) -> None:
    """Flag a mechanical timeframe the person did not write (client ban 7)."""
    for match in TIMEFRAME.finditer(practise):
        if match.group(0).lower() not in message.lower():
            raise ModelRetry(
                f'Remove "{match.group(0)}". Use a natural moment from their life, not a timeframe they did not write.'
            )


def check_punctuation(card: Card | LoveJoyCard) -> None:
    """No semicolon in the hook, no quotations, and no question marks outside expanded (at most one there)."""
    fields = card.model_dump()
    # A crisis card may use a semicolon.
    if not is_crisis(card) and ";" in fields["hook"]:
        raise ModelRetry("The hook has a semicolon. Write two full sentences instead.")
    for name in ("hook", "expanded", "closing"):
        if any(mark in fields[name] for mark in ('"', "\u201c", "\u201d")):
            raise ModelRetry(
                f"The {name} has a quotation. Do not quote; say it in your own sentence."
            )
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
def get_agent(perspective: str) -> Agent[None, Card | LoveJoyCard | Fallback]:
    agent = Agent(
        config.model_name(perspective),
        output_type=[
            LoveJoyCard if perspective == "love_joy" else Card,
            Fallback,
        ],
        system_prompt=build_system_prompt(perspective),
        retries=8,
    )

    @agent.system_prompt
    def _today() -> str:
        # Read on every run, so a cached agent still knows today's date.
        return today_line(datetime.now(config.DISPLAY_TZ))

    @agent.output_validator
    def _check_card(ctx: RunContext[None], output):
        if isinstance(output, CARDS):
            # Safety outranks word limits: a crisis card skips the hard limits.
            if not is_crisis(output):
                check_hook_length(output.hook, perspective)
                check_expanded(output.expanded, perspective)
                check_practise(output.practise, perspective)
                check_closing(output.closing, perspective)
            if perspective == "love_joy":
                check_dash(output)
            # Love & Joy V4 states word limits only.
            if perspective != "love_joy":
                check_stock_word(f"{output.hook} {output.expanded} {output.closing}")
                check_punctuation(output)
            if perspective == "willingness":
                message = ctx.prompt if isinstance(ctx.prompt, str) else ""
                check_reassurance(f"{output.hook} {output.expanded} {output.closing}")
                check_unwritten(
                    f"{output.hook} {output.expanded} {output.practise} {output.closing}",
                    message,
                )
                if not is_crisis(output):
                    check_plan(output.reflection)
                    check_timeframe(output.practise, message)
        return output

    return agent


# A draft that speaks of danger or self-harm is shown as it is, never corrected.
SAFETY = re.compile(
    r"safety first|safety comes first|suicid|self-harm|(hurt|harm)(ing)? yourself"
    r"|not want(ing)? to (live|be alive)|emergency|crisis",
    re.IGNORECASE,
)


def is_safety_draft(draft: LoveJoyCard) -> bool:
    fields = [str(getattr(draft, name)) for name in LoveJoyCard.model_fields]
    return is_crisis(draft) or bool(SAFETY.search(" ".join(fields)))


def check_corrected(card: CorrectedCard) -> CorrectedCard:
    check_hook_length(card.hook, "love_joy")
    check_expanded(card.expanded, "love_joy")
    check_closing(card.closing, "love_joy")
    if word_count(card.expanded) < 30:
        raise ModelRetry("expanded is too short. Write 35 to 50 words.")
    check_practise(card.practise, "love_joy")
    if word_count(card.practise) < 20:
        raise ModelRetry(
            "practise is too short. Write 25 to 45 words in full sentences."
        )
    return card


def correct_love_joy(
    text: str, draft: LoveJoyCard, prompt: str | None = None, model=None
):
    """The second call: rewrite the draft the way the client does. Returns the run result."""
    corrector = Agent(
        model or config.model_name("love_joy"),
        output_type=CorrectedCard,
        system_prompt=prompt
        or (PROMPT_DIR / "dump" / "love_joy_correct.md").read_text(encoding="utf-8"),
        retries=8,
    )
    corrector.output_validator(check_corrected)
    parts = "\n".join(
        f"- {name}: {getattr(draft, name)}"
        for name in ("hook", "expanded", "practise", "closing")
    )
    return corrector.run_sync(
        f"The person's message:\n{text}\n\nThe draft:\n{parts}",
        model_settings={
            "max_tokens": config.settings.max_output_tokens,
            **(
                {"thinking": config.reasoning_effort("love_joy")}
                if config.reasoning_effort("love_joy")
                else {}
            ),
        },
        timeout=config.settings.request_timeout,
    )


def run_cost(result) -> float | None:
    """US dollars, or None when the model has no price data (e.g. "test")."""
    try:
        return float(
            sum(
                m.cost().total_price
                for m in result.all_messages()
                if isinstance(m, ModelResponse)
            )
        )
    except Exception:
        return None


def _run_card(situation: str, perspective: str):
    """_run, then the Love & Joy correction. Returns (text, output, input tokens, output tokens, cost)."""
    text, result, cost = _run(situation, perspective)
    output, usage = result.output, result.usage
    tokens = [usage.input_tokens, usage.output_tokens]
    if (
        config.CORRECT_LOVE_JOY
        and isinstance(output, LoveJoyCard)
        and not is_safety_draft(output)
    ):
        try:
            second = correct_love_joy(text, output)
        except Exception:  # the person always gets a card: show the first draft
            logger.exception("Love & Joy correction failed, showing the draft")
        else:
            new = second.output
            output = output.model_copy(
                update={
                    f: getattr(new, f)
                    for f in ("hook", "expanded", "practise", "closing")
                }
            )
            tokens = [
                tokens[0] + second.usage.input_tokens,
                tokens[1] + second.usage.output_tokens,
            ]
            extra = run_cost(second)
            cost = None if cost is None or extra is None else cost + extra
            print(f"[love_joy] [corrected] {output}")
            print(
                f"[love_joy] [usage, both calls] in={tokens[0]} out={tokens[1]} est_cost={cost}"
            )
    return text, output, *tokens, cost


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
                        {"thinking": config.reasoning_effort(perspective)}
                        if config.reasoning_effort(perspective)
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

    if getattr(result.output, "teaching", None):
        print(f"[{perspective}] [teaching] {result.output.teaching}")

    usage = result.usage
    print(result.output)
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


def get_cards(
    situation: str,
) -> list[tuple[str, Card | LoveJoyCard | None, int | None, bool]]:
    """Run every perspective in parallel. One (perspective, card, saved card id, failed)
    per perspective, in config.PERSPECTIVES order. The card is None when the model returned
    FALLBACK (not a personal issue) or the call failed, and neither is saved. The id is None
    when saving failed or config.LOCAL_DB is True. Raises the first error only when every perspective failed."""
    shown = {
        "willingness": config.SHOW_WILLINGNESS,
        "love_joy": config.SHOW_LOVE,
    }
    perspectives = [p for p in config.PERSPECTIVES if shown.get(p, True)]
    if not perspectives:
        raise UserError(config.ERROR_NO_PERSPECTIVE)
    with ThreadPoolExecutor() as pool:
        futures = {p: pool.submit(_run_card, situation, p) for p in perspectives}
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
            text, output, tokens_in, tokens_out, cost = future.result()
            if isinstance(output, CARDS):
                card = output
                if not config.LOCAL_DB:
                    try:
                        card_id = db.save_card(
                            text,
                            card.model_dump(),
                            config.model_name(perspective),
                            tokens_in,
                            tokens_out,
                            cost,
                            perspective,
                        )
                    except Exception:  # never hide the card because saving failed
                        logger.exception("Could not save card")
        results[perspective] = (perspective, card, card_id, perspective in errors)
    return [results[p] for p in perspectives]
