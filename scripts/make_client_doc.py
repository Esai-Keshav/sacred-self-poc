"""Build the client prompt doc (Markdown, import into Notion).

Prompts come from prompts.build_system_prompt verbatim. Explanations are the
only hand-written text. Regenerate after any prompt or config change:

    uv run python scripts/make_client_doc.py
"""

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import agent
import config
from prompts import build_system_prompt

OUT = Path(__file__).parent.parent / "docs" / "client-prompts.md"


def fields(model) -> str:
    rows = []
    for name, f in model.model_fields.items():
        shown = "shown" if name in ("expanded", "hook", "practise", "closing") else "hidden"
        rows.append(f"| {name} | {shown} | {f.description} |")
    return "\n".join(rows)


def doc() -> str:
    w = build_system_prompt("willingness")
    l = build_system_prompt("love_joy")
    return f"""# Sacred Self — AI Prompts

Client review copy. Generated {date.today().isoformat()} from the live codebase. Do not edit prompts here; edit the source files and regenerate.

| Field | Value |
|---|---|
| Version | |
| Owner | |
| Approved by | |
| Date approved | |

## How a card is generated

1. The person types one short thought about their own life.
2. The app sends that thought to the model twice, in parallel: once as Willingness + Reason, once as Love & Joy.
3. Each call returns one structured card: hook, expanded text, practise, closing, plus hidden notes.
4. Code checks the card (lengths, punctuation, banned phrases). A failed check goes back to the model to rewrite, up to 8 times.
5. A passing card is saved and shown. A non-personal message (general knowledge, coding, news) returns no card.

## Inputs passed to the AI

### Per request (changes every time)

- The person's thought, exactly as typed, stripped of surrounding whitespace. Maximum {config.settings.max_input_chars} characters. Empty input is refused.
- Today's date, for example "Today is Friday, 20 November 2026." Added per run so the cached prompt stays current.
- Nothing else. No name, account, past cards, feedback, or conversation history reaches the model.

### Per perspective (fixed until the prompt files change)

Willingness + Reason loads only `prompt/willingness_reason.md`. It holds the purpose, the thinking steps, 22 teachings, card and voice rules, client corrections and worked examples. Its crisis section is {"included" if config.CRISIS_RULES else "left out"} (`CRISIS_RULES = {config.CRISIS_RULES}`).

Love & Joy loads only `prompt/love_joy.md`, which carries its own rules, safety safeguards, voice and examples.

Love & Joy limits are written in its own file. Willingness numbers are filled from config at build time: hook {config.HOOK_MIN_WORDS}–{config.HOOK_MAX_WORDS} words, expanded {config.EXPANDED_MIN_WORDS}–{config.EXPANDED_MAX_WORDS}, closing {config.CLOSING_MIN_WORDS}–{config.CLOSING_MAX_WORDS}, practise {config.practise_words("willingness")}.

### Output format sent with every call

The model must fill these fields, in this order. Hidden fields shape the visible card but are never shown to the person.

#### Willingness + Reason card fields

| Field | Shown to person? | Instruction sent to the model |
|---|---|---|
{fields(agent.Card)}

#### Love & Joy card fields

Four fields only, with their own descriptions. There is no `reflection` or `teaching`.

| Field | Shown to person? | Instruction sent to the model |
|---|---|---|
{fields(agent.LoveJoyCard)}

### Model settings (sent with every call)

- Model: {config.MODEL_NAME}
- Max output tokens: {config.settings.max_output_tokens}
- Reasoning effort: {config.REASONING_EFFORT or "not sent"}
- Temperature: not sent (this model rejects it)
- Timeout: {config.settings.request_timeout:.0f} seconds per call

## Full prompt — Willingness + Reason

Everything the model receives as system prompt for a Willingness + Reason card, which is that file alone with the word limits filled in.

```text
{w}
```

## Full prompt — Love & Joy

Everything the model receives as system prompt for a Love & Joy card, which is the Love & Joy file alone.

```text
{l}
```

## Appendix: checks applied after the model replies (code, not prompt)

- Word ranges per field, with {config.WORD_LIMIT_SLACK} words of slack before a rewrite is requested.
- No semicolons or quotation marks in hook, expanded, or closing. At most one exclamation mark, and only at the end of hook or practise (expanded may hold one for Willingness, none for Love & Joy). No question marks outside expanded, at most one inside it.
- The word "sting" (and variants) is rejected.
- Love & Joy is checked for word limits only. The punctuation, "sting" and reassurance checks below do not apply to it.
- Reassurance phrases are rejected for Willingness ("not a verdict", "does not define you", and similar). The card must shift the seeing, not comfort the hurt.
- For Willingness, loaded words the person never wrote (urgency, impatient, pushy, rushing, pace) are rejected.
- Crisis cards (Willingness: teaching "none"; Love & Joy: "Your safety comes first" in expanded) skip the reassurance check and may use a semicolon.

## Change log

| Date | Change | By |
|---|---|---|
| {date.today().isoformat()} | First client copy generated from live prompts | |
"""


if __name__ == "__main__":
    OUT.write_text(doc(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes)")
