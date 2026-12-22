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
from prompts import COMMON_FILES, LOVE_JOY_FILES, build_system_prompt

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
2. The app sends that thought to the model twice, in parallel: once as Willingness, once as Love & Joy.
3. Each call returns one structured card: hook, expanded text, practise, closing, plus hidden notes.
4. Code checks the card (lengths, punctuation, banned phrases). A failed check goes back to the model to rewrite, up to 8 times.
5. A passing card is saved and shown. A non-personal message (general knowledge, coding, news) returns no card.

## Inputs passed to the AI

### Per request (changes every time)

- The person's thought, exactly as typed, stripped of surrounding whitespace. Maximum {config.settings.max_input_chars} characters. Empty input is refused.
- Today's date, for example "Today is Friday, 20 November 2026." Added per run so the cached prompt stays current.
- Nothing else. No name, account, past cards, feedback, or conversation history reaches the model.

### Per perspective (fixed until the prompt files change)

Willingness loads these common files, in this order: {", ".join(f"`prompt/{name}`" for name in COMMON_FILES)}. Together they cover scope, grounding rules, the decision ladder, voice and tone, card field rules, practise rules, the crisis exception, and the final check. It then adds `prompt/willingness.md`, with its 22 teachings from `prompt/teachings.md` inserted at the `{{TEACHINGS}}` marker.

Love & Joy loads only {", ".join(f"`prompt/{name}`" for name in LOVE_JOY_FILES)}, then `prompt/love_joy.md`, which carries its own perspective shifts, principles, safeguards and field rules.

Numbers in the prompt text are filled from config at build time: hook {config.HOOK_MIN_WORDS}–{config.HOOK_MAX_WORDS} words, expanded {config.EXPANDED_MIN_WORDS}–{config.EXPANDED_MAX_WORDS}, closing {config.CLOSING_MIN_WORDS}–{config.CLOSING_MAX_WORDS}, practise {config.practise_words("willingness")} for Willingness and {config.practise_words("love_joy")} for Love & Joy.

### Willingness only

Willingness also gets the v5 voice guide (`prompt/language_v5.md`, chosen by `PROMPT_VERSION = "{config.PROMPT_VERSION}"`) and 8 worked examples in the `EXAMPLES_V5` list in `prompts.py`. Love & Joy gets no voice guide and has its own examples in the `EXAMPLES_LOVE_JOY` list.

### Output format sent with every call

The model must fill these fields, in this order. Hidden fields shape the visible card but are never shown to the person.

#### Willingness card fields

| Field | Shown to person? | Instruction sent to the model |
|---|---|---|
{fields(agent.Card)}

#### Love & Joy card fields

Same fields, same order. Six descriptions differ: `reflection`, `teaching`, `expanded`, `hook`, `practise` and `closing`.

| Field | Shown to person? | Instruction sent to the model |
|---|---|---|
{fields(agent.LoveJoyCard)}

### Model settings (sent with every call)

- Model: {config.MODEL_NAME}
- Max output tokens: {config.settings.max_output_tokens}
- Reasoning effort: {config.REASONING_EFFORT or "not sent"}
- Temperature: not sent (this model rejects it)
- Timeout: {config.settings.request_timeout:.0f} seconds per call

## Full prompt — Willingness

Everything the model receives as system prompt for a Willingness card, in order: common rules, the Willingness file with teachings inserted, the v5 voice guide, then the examples.

```text
{w}
```

## Full prompt — Love & Joy

Everything the model receives as system prompt for a Love & Joy card, in order: the common language, identity and voice, and crisis files, then the Love & Joy file. No voice guide; its own examples come last.

```text
{l}
```

## Appendix: checks applied after the model replies (code, not prompt)

- Word ranges per field, with {config.WORD_LIMIT_SLACK} words of slack before a rewrite is requested.
- No semicolons or quotation marks in hook, expanded, or closing. At most one exclamation mark, and only at the end of hook or practise (expanded may hold one for Willingness, none for Love & Joy). No question marks outside expanded, at most one inside it.
- The word "sting" (and variants) is rejected.
- Reassurance phrases are rejected for Willingness and Love & Joy ("not a verdict", "does not define you", and similar). The card must shift the seeing, not comfort the hurt.
- For Willingness, loaded words the person never wrote (urgency, impatient, pushy, rushing, pace) are rejected.
- Crisis cards (teaching "none") skip the reassurance check and may use a semicolon.

## Change log

| Date | Change | By |
|---|---|---|
| {date.today().isoformat()} | First client copy generated from live prompts | |
"""


if __name__ == "__main__":
    OUT.write_text(doc(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes)")
