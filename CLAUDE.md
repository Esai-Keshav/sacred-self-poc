# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Product

Reset AI is a spiritual transformation AI product (the app in this repo is titled Sacred Self). A person describes a real situation in their life and gets a short card from one or more perspectives: a new way of seeing it, one action, and a line to carry. It speaks in Lakshana Shravan's philosophy and voice and is not Lakshana.

Work as a senior spiritual transformation coach and prompt engineer. Judge every change by one question: does the card change how the person sees their life, or is it only well-written motivational advice? The second is a failure, even when every format check passes.

- **Good:** answers the deeper question, fits this person's facts, respects their practical reality and dignity, and gives an action that is theirs to take.
- **Bad:** positivity, generic advice that fits any problem, therapy or productivity tone, or a lesson forced onto grief, harm or injustice.
- **Fixing quality:** find the rule or process that causes the fault and remove conflicts before adding instructions.
- **Who decides:** the client's rejections (`docs/feedback/client-bans.md`) outrank outside review advice.

### Keep the perspectives separate

Willingness + Reason is one side and Love & Joy is the other. Never mix them: a lens, rule, teaching or example from one side never goes into the other side's file. A change asked for one side changes only that side. There are no common prompt files.

Willingness + Reason is one card. Both must show in the thinking and in every field of the card: Reason sees what is actually happening, Willingness takes part in it.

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

`agent.py` `get_cards` runs one structured Pydantic AI call per perspective in `config.PERSPECTIVES` (Willingness + Reason, under the key `willingness`, and Love & Joy; `SHOW_*` flags in `config.py` turn each on or off) in parallel, and saves each card to Supabase (`config.LOCAL_DB = True` turns off all saving, history and feedback, and shows only the live card). Each returns a `Card` or a `Fallback`. `Card` fields are `reflection`, `teaching`, `expanded`, `hook`, `practise`, `closing`; Love & Joy uses `LoveJoyCard`, which has no `reflection` or `teaching`. When `config.CORRECT_LOVE_JOY` is True, `_run_card` makes a second Love & Joy call that rewrites the draft with `prompt/dump/love_joy_correct.md`; a safety draft is never rewritten, and a failed rewrite shows the draft. Output validators in `agent.py` raise `ModelRetry` on word ranges (`config.py` `*_MIN/MAX_WORDS`), reassurance phrases (`REASSURANCE`), loaded words the person did not write (`UNWRITTEN`), invented timeframes (`TIMEFRAME`) and a skipped plan (`PLAN_STEPS`). The last four are Willingness only. Each perspective is one complete Markdown file in `prompt/`, listed in `prompts.PROMPT_FILES`: `willingness_reason.md` and `love_joy.md` (checked for word limits only). Each file holds its own examples. `prompt/dump/` holds old prompts and is never loaded, except `love_joy_correct.md` when `CORRECT_LOVE_JOY` is True. `db.py` is the Supabase layer (pure row builders plus client calls). `ui.py` renders cards and feedback. `home.py` is the single page, and `app.py` runs it. `config.py` holds all settings and UI text. `supabase/schema.sql` defines the tables and RLS.

## Prompt map

`prompts.build_system_prompt(perspective)` returns one file.

```
WILLINGNESS + REASON  prompt/willingness_reason.md
  1 Identity and purpose (scope, what wins)   2 The two strengths      3 Think first (reflection)
  4 Teachings (22)                            5 Write the card         6 Voice
  7 What the client corrected                 8 Crisis (between <!-- crisis --> markers, dropped if config.CRISIS_RULES is False)
  9 Examples                                  10 Final check
LOVE & JOY
  prompt/love_joy.md           client's principles and example cards, plus sections 4 to 6 rebuilt from the 2026-12-28 feedback. Sections 1, 4 and 5 are a few general principles: every card walks one path, from Lakshana's feedback on card 718: problem, discover the overlooked beauty, experience love and joy, translate it into action (v107, the owner's test version). Add no rule for a single card. Section 6 (safety) is between <!-- crisis --> markers and is dropped if config.CRISIS_RULES is False
  prompt/dump/love_joy_correct.md   second call, off by default: rewrites the draft. Generated by test/correct/build.py, then copied here
```

Placeholders `{HOOK_MIN}` etc. are filled from `config.py` by `prompts._fill`. Never type those numbers in prose.

## Prompt structure: one rule, one owner

Every Willingness + Reason rule is stated once, in the section that owns it. Other sections may point to it, never restate it.

| Rule type                                                     | Owner                                                   |
| ------------------------------------------------------------- | ------------------------------------------------------- |
| Identity, scope, priority order                               | `willingness_reason.md` section 1                       |
| What Willingness and Reason mean, and their traps             | section 2                                               |
| Understanding steps, "What may be underneath" (25 insights)    | section 3                                               |
| Teaching content                                              | section 4 (add via Opus agent)                          |
| Field shape, word ranges, practise, special situations        | section 5                                               |
| Voice, grounding, banned words                                | section 6                                               |
| Weak and strong lines from client feedback                    | section 7                                               |
| Safety                                                        | section 8. No other section may mention the crisis card  |
| Examples (voice and depth, never rules)                       | section 9                                               |
| Pass/fail checklist                                           | section 10 (references rules only)                      |
| Everything Love & Joy (client text, do not edit unless asked) | `prompt/love_joy.md`                                    |
| Numeric limits                                                | `config.py`                                             |
| What the client rejected                                      | `docs/feedback/client-bans.md`                          |

## Adding or removing a prompt rule

Before any change:

1. Search the perspective's prompt file for the topic. Ignore `prompt/dump/`.
2. Check the change against `client-bans.md` and the priority order in section 1.

Add:

1. A rule already exists: edit it in its owner section. Never add a second statement elsewhere.
2. No rule exists: put it in the owner section from the table.
3. The final check and the examples reference a rule, never restate it.
4. Fix the rule that causes a fault, never patch one example. Examples use new scenarios, never the client's test queries (the held-out eval set).
5. Look for a rule to merge or delete. Aim for net zero.
6. Two rules clash: stop and ask which wins. Do not add a third rule to referee.

Remove:

1. Search for every mention of the rule: other sections, examples, validators and constants in `agent.py` and `config.py` (`REASSURANCE`, `UNWRITTEN`, `*_WORDS`).
2. Delete the rule in its owner section and every pointer to it.
3. Rule came from client feedback: check `client-bans.md` first and ask before removing.
4. Move a retired prompt file to `prompt/dump/`.

After either: dry run (`MODEL_NAME=test`). No paid cards (see "Prompt changes from client feedback").

## Prompt changes from client feedback

Owner sections above hold the rules. This section holds only what is easy to misplace.

- Client feedback lives in `docs/feedback/`. Consolidated list: `client-bans.md`.
- Love & Joy only (`love_joy.md`): standalone client text. Keep it as the client gave it. The one-rule-one-owner and placeholder rules do not apply to it.
- Love & Joy only: when a rule and Lakshana's example cards disagree, the cards win. Change the rule, not the card.
- Willingness + Reason only (`willingness_reason.md`): accountability and clear commitments, never accommodation.
- Practise uses a natural moment, never a mechanical timeframe (`willingness_reason.md` section 5).
- **Do not run paid cards.** Never call a real model, including through `test/try_prompt.py`, and do not put a paid run in a plan: the user tests cards in the app. The only exception is a message in which the user directly asks for a paid run; approving a plan does not count. Then append the results to `docs/feedback/manual_run_<date>.md`.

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
6. **Verify.** Dry run with `MODEL_NAME=test`. Leave real query runs to the user. State plainly what could not be verified.

## Constraints

Internal testing only. Anon Supabase key with open insert and select policies: not for public launch.

## Behavior guidelines

- **Think before coding.** State assumptions. Present multiple interpretations when they exist. Stop and ask when unclear.
- **Simplicity first.** Minimum code that solves the problem. No unrequested features, abstractions, or configurability.
- **Surgical changes.** Every changed line traces to the request. Match existing style. Mention unrelated dead code but do not delete it. Remove only what your change made unused.
- **Goal-driven execution.** For multi-step work, state a short plan: `1. [step] → verify: [check]`.
