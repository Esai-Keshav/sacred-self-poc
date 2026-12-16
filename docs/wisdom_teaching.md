# Plan: make the wisdom teaching drive the card (Willingness + Love & Joy)

## Context

Client feedback: the approach lacks wisdom teaching. Her order is: 1) listen to the problem, 2) choose the fitting wisdom teaching, 3) write expanded and hook from that teaching, 4) write practise.

The prompt already has teaching lists (Willingness: 9 at `willingness.md:71-83`; Love & Joy: 9 Love + 3 Joy at `love_joy.md:35-53`). So the lists are not the problem. Your answers: the gap is that **the teaching is not visible in the card**; keep the current lists and **improve matching**; apply to **Willingness and Love & Joy**; use **prompt + reflection steps only** (no new field, no second call); and the card must **frame the teaching with the user's own thought, not state wisdom as a plain line**.

## Where it breaks today (why the teaching is invisible)

1. **Picked, but never matched.** `willingness.md:34` says "Choose ONE teaching that dissolves the Root" with no rule for how. `love_joy.md:62` same. The model grabs a familiar one.
2. **Chosen after the thinking is done, used late.** The teaching only shows up in expanded paragraph 2 (`willingness.md:138`), after paragraph 1 has already turned the belief by other means. Hook and expanded are written from the Root, not from the teaching.
3. **No "in their words" step.** `willingness.md:83` says translate it, but the reflection (`agent.py:27`, `:47`) has no slot where the model writes the teaching in the person's own nouns. Without that, it writes either nothing or plain wisdom ("Challenges refine us").
4. **No check at the end.** Neither final list (`willingness.md:245`, `love_joy.md:176-184`) asks "is the teaching in the card, in their terms?".
5. **Tension to settle:** `language_common.md:11` says never restate the problem. Framing with the user's thought means using their belief once. Rule: quote or echo only their **belief words** ("never", "nobody", "my fault") as the thing the teaching turns. Never retell the events.

## Changes (the 4-step order)

Order in reflection: listen → match teaching → say it in their terms → split the idea → closing. Then write expanded, hook, practise.

### A. Matching table (new, one per perspective)

- `prompt/willingness.md`, right after the teachings list (`:81`): a short table "Root belief → teaching". Draft:
  - over-responsibility / "it all depends on me" → 3 (effort ours, results not)
  - waiting for others to change → 5 (the key is within)
  - envy, comparison, a peer's success → 9 and 6
  - setback, failure, rejection → 1
  - anger, irritation, being disturbed → 2
  - scattered, overwhelmed, too many demands → 4
  - heavy, purposeless, "why continue" → 7
  - stuck, hesitant, "what if I fail" → 8
  - Rule: if two fit, pick the one that answers the deeper question (step 2). Never pick by familiarity.
- `prompt/love_joy.md`, after `:53`: same idea. Draft: conflict between two people → Love 2 or 3; grudge or hurt → Love 4; cannot say no → Love 5 and 6; giving without return → Love 7; one mistake or one bad moment → Love 1 and 8; clash of ways → Love 9. Joy: defending, comparing, controlling → Joy 1; closed expectation → Joy 2; a burden that holds a hoped-for good → Joy 3 (already compulsory at `:53`).
- I will confirm every row against the actual teaching wording before writing (the table above is a draft).

### B. Reflection steps (`agent.py`)

- `Card.reflection` (`:27`): after "7) real or imagined", replace "5) teaching: the ONE teaching that turns the root" with two steps: **teaching match** (name the teaching from the matching table, one line why it fits the root and the deeper question) and **teaching in their words** (one line: the teaching said using their own belief word and their own nouns; if that line could be said to anyone, redo). Then the existing "split the idea" step uses it: hook gets the door into it, expanded gets the working-out of it.
- `LoveJoyCard.reflection` (`:47`): same two steps, replacing "one Love and one Joy teaching".
- Raise the word caps again (now 190): about 210. Check `agent.py` `check` code for any limit on reflection length before changing.

### C. Prompt text

- `prompt/willingness.md:26-36` (How to think): step 6 becomes "Match ONE teaching (use the table) and write it in their words". Step 8 "Join them" stays.
- `prompt/willingness.md:137-138` (expanded): paragraph 1 turns their belief with the teaching, in their own nouns. Paragraph 2 lands it on a concrete gap or habit and the long view. Remove the line that lets the teaching appear only in paragraph 2.
- `prompt/willingness.md:83`: add "Never state the teaching as a plain saying. Say it as a turn of their own thought: their belief word in, the new seeing out." Keep the existing ban on formulas.
- `prompt/love_joy.md:62` and `:96-97`: same change for Love (paragraph 1) and Joy (paragraph 2).
- `prompt/language_common.md:11` and `:66`: one added exception line: "You may use their own belief words once, as the thing the teaching turns. Never retell the events."
- `prompt/language_common.md` Response pattern (`:58-66`): reorder wording to listen → teaching → shift. Step 4 says the shift comes from the chosen teaching.
- Final lists: add one question to `willingness.md:245` area and `love_joy.md:176-184`: "Is one teaching clearly at work in the card, framed in their own thought, and not as a plain saying?"

### D. Examples (`prompts.py` EXAMPLES_V5)

Read all 7 and check which teaching each shows and whether it is framed in their thought. Fix only the ones that state wisdom as a plain line. Examples win over rules, so this matters.

## Not in scope

Reason perspective, new teachings, a new schema field, a second model call, DB/UI. If the client later wants the teaching shown or stored as a field, that is a separate plan.

## Verify (outside judge, per be-ambitious)

1. `grep` checks: matching table present in both files; the new reflection steps in `agent.py`; `uv run pytest` (13 tests).
2. Same 3 cases as before: 2 written by Opus (one "it all depends on me" belief, one comparison or envy), 1 from `docs/feedback`. Run each through willingness and love_joy on `MODEL_NAME`, no DB save (call `agent.get_agent(p).run_sync`, not `get_cards`). Compare before (git stash) and after.
3. Judge: an Opus subagent answers per card, quoting text: Which teaching is at work? Is it in the person's own terms? Could this line fit any message? Pass = 5 of 6 cards name a fitting teaching and none state it as a plain saying.
4. Also run `scripts/grade.py` (`spiritual_grade`, `love_grade`) on the same cards, if it needs no extra setup.
5. Not verifiable without a live key: that the client likes the voice. She should read 3 cards.

## Open decision for you (default in brackets)

Whether the teaching may be named in the reflection only [yes], or also shown by name in the card [no, per "frame it with the user's thought"].

---

# Getting the wisdom list from the client and adding it to the prompt

## 1. Ask her to fill one row per teaching

Send her this table (copy into a doc or sheet). One row per teaching. Five columns, short answers.

| # | Name (2-4 words) | The teaching in one plain sentence | Fits when the person believes... | How she would say it to this person (one example, in her voice) | Never confuse it with / never say |
| --- | --- | --- | --- | --- | --- |
| 1 | Effort is ours, results are not | Our part is sincere effort. The fruit is not ours to carry. | "It all depends on me." "If I fail, it is my fault." | "Do your part with your whole heart. What comes back is not yours to hold." | Not "don't care about results". Not a promise of success. |

Ask her for 3 things beyond the rows:

- **Which perspective each belongs to:** Willingness (act, learn, offer), Love & Joy (hold people, open the heart), or both.
- **A priority mark** on the 5 she uses most.
- **Two real person messages per teaching** that she would give this teaching to. These become test cases.

Why these columns: "Fits when..." becomes the matching table. "How she would say it" becomes the "in their words" model. "Never confuse" becomes the guard rails.

## 2. Where it goes in the prompt

- New file `prompt/teachings.md`, with one section per perspective (`## Willingness`, `## Love & Joy`). Each teaching keeps its five columns.
- `prompts.py` `build_system_prompt` reads that file and inserts the matching section into the perspective prompt, using a placeholder such as `{TEACHINGS}` in `willingness.md` and `love_joy.md`. The same pattern as `_fill`, which already puts config values into the prompt.
- The hard-coded lists in `willingness.md:71-83` and `love_joy.md:35-53` are removed once the file is live, so there is one source.
- The "Root belief → teaching" matching table is built from the "Fits when" column. Write it by hand the first time, then keep it in the same file so it is edited in one place.

## 3. Steps once she answers

1. Paste her answers into `prompt/teachings.md`. Keep her words. Fix only typos.
2. Check each teaching passes the card rules: secular and plain words (`language_common.md` Language rule), no promise of results, no banned phrase (`language_v5.md`).
3. Wire the placeholder in `prompts.py` and the two perspective files.
4. Add a test in `tests/test_checks.py`: every teaching has all five fields, and the built prompt contains each teaching name.
5. Run her 2 sample messages per teaching through the cards (no DB) and have Opus judge: right teaching picked, framed in their thought, not a plain saying.
6. She reads 3 cards and signs off.

## 4. Risks

- Her teachings may use faith or Sanskrit words. The card rules ban those (`language_common.md` Language). Decide with her: keep the teaching, but the card says it in plain words.
- More than about 15 teachings makes matching worse. Ask her to mark the 5 to 9 she uses most.
- If two teachings fit the same belief, the "Fits when" column must say which one wins. Ask her.
