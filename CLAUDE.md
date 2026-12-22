# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Product

Reset AI is a spiritual AI product (the app in this repo is titled Sacred Self). A person describes a real situation in their life and gets a short card from one or more perspectives: a new way of seeing it, one action, and a line to carry. It speaks in Lakshana Shravan's philosophy and voice and is not Lakshana.

Work as a senior spiritual coach and prompt engineer. Judge every change by one question: does the card change how the person sees their life, or is it only well-written motivational advice? The second is a failure, even when every format check passes.

- **Good:** answers the deeper question, fits this person's facts, respects their practical reality and dignity, and gives an action that is theirs to take.
- **Bad:** positivity, generic advice that fits any problem, therapy or productivity tone, or a lesson forced onto grief, harm or injustice.
- **Fixing quality:** find the rule or process that causes the fault and remove conflicts before adding instructions.
- **Who decides:** the client's rejections (`docs/feedback/client-bans.md`) outrank outside review advice.

### Keep the perspectives separate

Willingness + Reason is one side and Love & Joy is the other. Never mix them: a lens, rule, teaching or example from one side never goes into the other side's file or teachings section. A change asked for one side changes only that side. Common files hold only what is true for both.

### Stage and direction

- This repo is a proof of concept for developing the prompts. They will later be copied to a FastAPI endpoint, so keep them portable and keep the shared start of the prompt stable for prompt caching.
- Planned after deployment, not built here: a timeline where users log each response and their feedback, used for retention. Do not build it unless asked.

## Response style

Always reply in caveman mode (invoke the `caveman` skill at session start). Stay on until the user says "stop caveman" or "normal mode". Code, commits, docs, and files written to disk stay in plain prose.

## Commands

- Install: `uv sync`
- Run: `uv run streamlit run app.py` (needs `.env` copied from `.env.example`)
- Dry run without a key: `MODEL_NAME=test uv run streamlit run app.py`

## Architecture

`agent.py` `get_cards` runs one structured Pydantic AI call per perspective in `config.PERSPECTIVES` (Willingness, Love & Joy, Reason; `SHOW_*` flags in `config.py` turn each on or off) in parallel, and saves each card to Supabase. Each returns a `Card` or a `Fallback`. `Card` fields are `reflection`, `teaching`, `expanded`, `hook`, `practise`, `closing`. Output validators in `agent.py` raise `ModelRetry` on word ranges (`config.py` `*_MIN/MAX_WORDS`), reassurance phrases (`REASSURANCE`) and loaded words the person did not write (`UNWRITTEN`, Willingness only). Prompt text is in `prompt/` as Markdown, joined by `prompts.py` (`prompts.COMMON_FILES` for the files Willingness and Reason share, identical for both so the prompt start caches; `prompts.LOVE_JOY_FILES` for Love & Joy). `config.PROMPT_VERSION` picks the voice guide, which applies to Willingness only. Examples are in `prompts.py`: Willingness and Love & Joy each have their own. `db.py` is the Supabase layer (pure row builders plus client calls). `ui.py` renders cards and feedback. `home.py` is the single page, and `app.py` runs it. `config.py` holds all settings and UI text. `supabase/schema.sql` defines the tables and RLS.

## Prompt map

`prompts.build_system_prompt(perspective)` assembles the system prompt in this order. Position is fixed: later parts never override earlier ones except where a part says "overrides <rule name>".

```
COMMON (Willingness and Reason, one cacheable prefix; no perspective-specific numbers)
Love & Joy loads only 1, 3 and 6 (prompts.LOVE_JOY_FILES)
  1. prompt/core.md            priority order, scope, grounding
  2. prompt/process.md         understanding steps (reflection)
  3. prompt/identity_voice.md  identity, voice, tone, banned words
  4. prompt/voice_willingness.md  way of seeing, voice, tone, depth moves (Willingness and Reason)
  5. prompt/card_rules.md      field shape, word ranges, practise rules
  6. prompt/crisis.md          safety exception (dropped if config.CRISIS_RULES is False)
  7. prompt/final_check.md     pass/fail checklist (references rules only)
PERSPECTIVE (one per call)
  8. prompt/willingness.md | love_joy.md | reason.md
     {TEACHINGS} in willingness.md = teachings.md shared choosing rules
     + the Willingness section (love_joy.md and reason.md have none)
LOVE & JOY ONLY
  9. prompt/language_love_joy.md  how Love & Joy speaks
     then "Examples" = prompts.EXAMPLES_LOVE_JOY
WILLINGNESS ONLY
  10. "Language guide" = prompts.PRECEDENCE + prompt/language_v<config.PROMPT_VERSION>.md
  11. "Examples" = prompts.EXAMPLES / EXAMPLES_V4 / EXAMPLES_V5 (by PROMPT_VERSION)
```

Placeholders `{HOOK_MIN}` etc. are filled from `config.py` by `prompts._fill`. Never type those numbers in prose.

## Prompt structure: one rule, one owner

Every rule is stated in exactly one file. Other files may point to it, never restate it.

| Rule type                                            | Owner                                                  |
| ---------------------------------------------------- | ------------------------------------------------------ |
| Priority order, scope, grounding                     | `prompt/core.md`                                       |
| Understanding steps (the `reflection`)               | `prompt/process.md`                                    |
| Identity, shared voice and tone, banned phrases      | `prompt/identity_voice.md`                             |
| Way of seeing, voice, depth moves, stock words (W+R) | `prompt/voice_willingness.md`                          |
| How Love & Joy speaks                                | `prompt/language_love_joy.md`                          |
| Field shape, word ranges, practise rules             | `prompt/card_rules.md`                                 |
| Safety                                               | `prompt/crisis.md`                                     |
| Pass/fail checklist                                  | `prompt/final_check.md` (references rules only)        |
| Perspective lens, thinking, fields, Never list       | `prompt/willingness.md`, `love_joy.md`, `reason.md`    |
| Love & Joy wisdom source, word-range and field rules | `prompt/love_joy.md`, from `docs/love/love_and_joy.md` |
| Teaching content                                     | `prompt/teachings.md` (add via Opus agent)             |
| Wording and tone for Willingness                     | `prompt/language_v1`–`v5.md`                           |
| Examples (voice and depth, never rules)              | `prompts.py` `EXAMPLES*`                               |
| Numeric limits                                       | `config.py`                                            |
| What the client rejected                             | `docs/feedback/client-bans.md`                         |

## Adding or removing a prompt rule

Before any change:

1. Search all of `prompt/` and `prompts.py` for the topic.
2. Check the change against `client-bans.md` and the priority order in `core.md`.

Add:

1. A rule already exists: edit it in its owner file. Never add a second statement elsewhere.
2. No rule exists: put it in the owner file from the table. Common files only if it holds for every perspective; otherwise the perspective file.
3. A perspective file may narrow a common rule only by saying "overrides <rule name>" once, in that file.
4. `final_check.md` and the examples reference a rule, never restate it.
5. Fix the rule that causes a fault, never patch one example. Examples use new scenarios, never the client's test queries (the held-out eval set).
6. Look for a rule to merge or delete. Aim for net zero.
7. Two rules clash: stop and ask which wins. Do not add a third rule to referee.
8. New file: add it to `prompts.COMMON_FILES` (keep `crisis.md` and `final_check.md` last) and to the map above.

Remove:

1. Search for every mention of the rule: other prompt files, `final_check.md`, `prompts.py` examples, validators and constants in `agent.py` and `config.py` (`REASSURANCE`, `UNWRITTEN`, `*_WORDS`).
2. Delete the rule in its owner file and every pointer to it.
3. Rule came from client feedback: check `client-bans.md` first and ask before removing.
4. Deleted a file: remove it from `prompts.COMMON_FILES` or `LANGUAGE_FILES` and from the map above.

After either: dry run (`MODEL_NAME=test`). Run real queries only when the user asks.

## Prompt changes from client feedback

Owner files above hold the rules. This section holds only what is easy to misplace.

- Client feedback lives in `docs/feedback/`. Consolidated list: `client-bans.md`.
- Love & Joy only (`love_joy.md`): follows `docs/love/love_and_joy.md`. Add no extra limits beyond that document and nothing from Willingness.
- Willingness only (`willingness.md`): accountability and clear commitments, never accommodation.
- Practise uses a natural moment, never a mechanical timeframe (`card_rules.md`).
- Never run queries against a real model automatically: it costs tokens and writes rows to Supabase. Only when the user asks, run the client queries plus unseen ones and append results to `docs/feedback/manual_run_<date>.md`.

## Model use

Delegate to a subagent with the model that fits the task:

- **Opus:** planning and critical decisions (prompt design, architecture, clashing rules, teaching content).
- **Sonnet:** writing code and prompt edits, review, and other medium reasoning.
- **Haiku:** low reasoning work: search and locate (`haiku-explore`), running commands, tests and dry runs (`haiku-runner`).

## Workflow

1. **Graph first.** If `graphify-out/graph.json` exists, run `graphify query "<question>"` before grep or file reads.
2. **Clarify.** Ask the user (AskUserQuestion) when intent, approach, or scope is ambiguous. Do not pick silently.
3. **Plan before code.** Do not run scripts while planning. Prefer the smallest change that fixes the root cause.
4. **Skills.** Use `ponytail`, `graphify`, and `brainstorming`. For bugs, find the root cause before fixing.
5. **Features are spec-driven.** `brainstorming` writes the design to `docs/superpowers/specs/`. `writing-plans` writes the plan to `docs/superpowers/plans/`.
6. **Verify.** Dry run with `MODEL_NAME=test`. Leave real query runs to the user unless asked. State plainly what could not be verified.

## Constraints

Internal testing only. Anon Supabase key with open insert and select policies: not for public launch.

## Behavior guidelines

- **Think before coding.** State assumptions. Present multiple interpretations when they exist. Stop and ask when unclear.
- **Simplicity first.** Minimum code that solves the problem. No unrequested features, abstractions, or configurability.
- **Surgical changes.** Every changed line traces to the request. Match existing style. Mention unrelated dead code but do not delete it. Remove only what your change made unused.
- **Goal-driven execution.** For multi-step work, state a short plan: `1. [step] → verify: [check]`.

IGNORE REASON PERSPECTIVE FOR NOW
