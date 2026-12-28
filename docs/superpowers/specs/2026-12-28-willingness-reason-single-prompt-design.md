# Merge Willingness + Reason into one prompt file

## Context

A Willingness card is built today from 10 Markdown files plus 8 examples in `prompts.py`: **10,271 words**. Reason is a separate 6,129-word prompt and is switched off. Love & Joy already works from one 4,212-word file.

The size hides rules that fight each other:

| Clash today | Fix in the new file |
| --- | --- |
| `language_v5.md` says it overrides Voice and Tone. `prompts.PRECEDENCE` says parts of the common files win. | One voice section, no override lines |
| `core.md`: never restate the problem in any field. `process.md` step 1: the card names both problems. | Never retell. Two problems are both answered, in one act |
| Reason speaks in "may" and names the feeling. Willingness bans both. | Speak with certainty about the shift. "May" only for motives and causes. A feeling only if they wrote it, once |
| Reason examples use "seven days" and "three months", and put the finishing line inside practise. | Natural moment only (client ban 7). Closing is its own field |
| `core.md` names Love & Joy inside the Willingness prompt. | Removed (perspectives stay separate) |

**Goal beyond the goal:** a card that changes how the person sees their life, from a prompt small enough to copy to FastAPI as one file.

**Your decisions:** one file and one card; Willingness + Reason in both the approach (thinking) and the response (every field of the card); keep the `CRISIS_RULES` switch; a small real comparison is allowed.

## The new `prompt/willingness_reason.md`

Target: **at most 4,500 words** including examples. Same section style as `love_joy.md`.

Both sides work together in the thinking and in the card the person reads. Reason without Willingness is cold analysis. Willingness without Reason is a pep talk. A card that shows only one fails the final check.

| Part | Reason gives | Willingness gives |
| --- | --- | --- |
| Thinking (`reflection`) | What happened, what is assumed, the cause, one clear distinction | What they can face, learn, try or release, even if the outcome is not favourable |
| hook | The new insight: the real issue under the complaint | Recognises a strength they showed and moves them forward |
| expanded | Paragraph 1: the distinction and why the pattern continues | Paragraph 2: the teaching, and the part that is theirs to take |
| practise | A step that makes something clear or tests the assumption | They go first, own their part and follow through |
| closing | A truth that follows from the distinction | It opens them to take part |

The two are one flowing message. The card never labels them. In fresh grief or mistreatment, Reason stays light and Willingness means protecting or feeling, not pushing.

1. **Identity and purpose.** Not Lakshana. Scope and Fallback. What wins when rules clash (one short list).
2. **Foundation, from the book, in our own words.** No author, level or quoted text (existing ban).
   - Willingness: letting go of inner resistance, taking part, being teachable, learning from setbacks, starting anywhere without feeling small. Responsible for effort, not result. *Its trap: overcommitment.*
   - Reason: fine distinctions, fact versus meaning, causes, context. *Its trap: analysis that misses the point.*
   - Left out on purpose: the "101 percent" passage that praises exhaustion. It clashes with the teaching on rest.
3. **Think first** (`reflection`). The client's five steps from `docs/willingness_reasoning_ai.md`: see the reality, look beneath, find the distinction, awaken willingness, turn it into life. This absorbs `process.md`, the lens steps and Reason's 7 checks and 10 distinctions.
4. **Teachings.** All 22 kept with the same numbers, in one table: teaching, pick when, not for.
5. **Write the card.** One block per field, following the table above, with `{HOOK_MIN}`-style placeholders. Practise rules live here only.
6. **Voice.** One merged list of words to use and avoid.
7. **What the client corrected.** Weak line, why it fails, strong line. Covers `client-bans.md` items 1-14 and 23-30. Love & Joy items stay out.
8. **Crisis section** between `<!-- crisis -->` markers, shortened from 763 words to about 250. Dropped when the switch is False. Nothing outside the markers refers to it.
9. **Examples.** About 10 full cards, each with short thinking notes, so the model sees both sides lead to the card. Built from the 12 current Willingness cards, each revised where Reason or Willingness is missing from a field, plus 2-3 new situations. No client test message is used.
10. **Final check.** Five questions, no restated rules. One asks whether both the clear distinction and the willing response can be seen in the card.

I write the teaching content myself: this session is Opus, as your memory note requires.

## Code changes

- **`prompts.py`**: `build_system_prompt` reads one file per perspective (`willingness` reads `willingness_reason.md`), then `_fill`, then the crisis markers. Remove `COMMON_FILES`, `LANGUAGE_FILES`, `PRECEDENCE`, `EXAMPLES_V5`, `language_guide`, `teachings` and `_render_examples`.
- **`agent.py`**: remove `ReasonCard` and the `reason` entries. Point the `Card.reflection` and `Card.teaching` descriptions at the new sections. Field names stay, so Supabase rows and `is_crisis` keep working.
- **`config.py`**: change the card label to "Willingness + Reason". The internal key stays `willingness`, so saved cards and the database keep working. Remove `PROMPT_VERSION`, `SHOW_REASON` and the `reason` entries. Word limits do not change. `SHOW_WILLINGNESS` stays False as you left it; set it to True to see the card.
- **`ui.py:34`**: use `.get()` for the label. Without this, History crashes on Reason cards already saved.
- **`scripts/make_client_doc.py`, `scripts/make_client_docx.py`**: drop the removed names and the Reason section.
- **`CLAUDE.md`**: update the architecture, prompt map, owner table and add/remove steps. Remove "IGNORE REASON PERSPECTIVE FOR NOW", which no longer applies.

Love & Joy prompt text and behaviour do not change.

## Dump folder: `prompt/dump/`

Nothing in the app loads it.

- Move with `git mv`: `core`, `process`, `identity_voice`, `voice_willingness`, `card_rules`, `crisis`, `final_check`, `language_v5`, `teachings`, `willingness`, `reason`, and the unused root file `love_joy_prompt.md`.
- Save the full old Willingness prompt as `willingness_before_merge.md` **before any edit**. It includes the 8 examples from `prompts.py` and is the baseline for the comparison.
- Stay in place: `love_joy_correct.md` (used when `CORRECT_LOVE_JOY` is True) and `test/love_joy_v*.md` (used by the test scripts).

## Order of work

1. Save this design to `docs/superpowers/specs/2026-12-28-willingness-reason-single-prompt-design.md` → verify: file exists.
2. Save the old prompt snapshot → verify: 10,271 words.
3. Write the new `willingness_reason.md` → verify: word target met, and every client ban above matches a line in the file.
4. Update tests, then code → verify: `uv run pytest`.
5. Move files to the dump folder, update scripts and `CLAUDE.md` → verify: search finds no leftover references.
6. Run the comparison → verify: results file written.
7. Refresh the code part of the graph with `graphify update .`

No commit unless you ask.

## Verification

- **Tests** (76 pass today). Update them to check: every example card passes all validators with no slack; all 22 teachings are present; no unfilled placeholder or marker remains; crisis text appears only when the switch is True; the Love & Joy prompt equals its file; a saved `reason` row still renders.
- **Dry run:** `MODEL_NAME=test` with Willingness on for that run only, plus both client document scripts.
- **Real comparison:** 8 messages on `gpt-6-luna`, old and new prompt, 16 cards. Four are client messages (the 13-year-old who stays stuck, quitting workout classes, illness breaking discipline, the husband's phone) and four are new. No retuning on these results without asking you.
- **You are the judge.** Cards go to `docs/feedback/manual_run_2026-12-28.md` as A and B in random order, with the key at the end. I report retries, tokens and cost per version, not a quality score of my own.
- **Not proven by this:** real crisis replies, because the switch is off and the 8 messages do not include one.
