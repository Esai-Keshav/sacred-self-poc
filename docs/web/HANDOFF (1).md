# Love & Joy card: handoff for Claude Code

Written 27 December 2026 for Claude Code, working on Aarathi's computer where the app code is. You have not seen the earlier chat. Everything you need is in this folder.

## 1. Where things stand

- The current version is **prompt 51 with schema 50 on `anthropic:claude-haiku-5-5`**. It works in one model call.
- It is the closest we have come to the client's own answers. The client has **not reviewed it yet**.
- Do not change the prompt until the client replies. Then change only what the client points to.
- Your first job is to put this version into the app, or check that it is already there.

## 2. Files in this folder

| File | What it is |
| --- | --- |
| `love_joy_v51.md` | Current prompt. Use the whole file. |
| `love_joy_card_v50.py` | Current schema, the `LoveJoyCard` class. It goes with prompt 51. There is no schema 51. |
| `love-joy-feedback.md` | The client's comments on 14 real cards, with the client's own replacement answers. This is the main standard. |
| `joy-feedback-report.md` | Our analysis of that feedback. Its notes about `agent.py` and the prompt describe an old version. |
| `ex.md` | The 15 example answers. They are also in section 8 of the prompt. |

## 3. The goal

The app is a spiritual coach. The `love_joy` card answers a personal problem in four parts: `hook`, `expanded`, `practise` and `closing`. The philosophy is by the client, Lakshana Shravan.

Answers should bring deep spiritual insight and inner transformation. The person should see their problem differently and leave with a bigger heart, not only with comfort, advice or a stronger position.

The client's order is: Problem → Discover overlooked beauty → Experience Love & Joy → Translate that into action.

## 4. Working rules from Aarathi

**Prompt and schema**
- Keep as few rules as possible. Prefer removing, merging or replacing a rule over adding one. Keep a new line only if it improves the answers.
- No conflicting rules. Say each rule in one place, and check the prompt against the schema.
- Check every rule against the client's own answers. If the client's answer would fail a rule, the rule is wrong.
- Keep rules general, with no details from one problem.
- Do not edit the client's example answers.
- Use one model call, with one prompt and one schema.

**Voice**
- A warm, loving, joyful person, not a counsellor. It should flow naturally.
- Deep philosophy in easy words. "12-year-old language" is about word choice only. It never makes the idea smaller.

**Money and testing**
- The budget is strict. Ask Aarathi before any paid model run, keep it small and say the cost first.
- For free checks of the code, use pydantic-ai's `TestModel`. It shows that the code runs. It says nothing about answer quality.
- Never print API keys or put them in files or chat.

## 5. What to do in the app

The feedback report says the prompt is `prompt/love_joy.md` and the class is `LoveJoyCard` in `agent.py`. We have not seen the current app code, so check these first.

1. Look at what the app uses now. Aarathi has already run this version, so some or all of it may be in place. Tell Aarathi what you find before you change anything.
2. Keep a copy of the present prompt and class, or commit them, so the change is easy to undo.
3. Replace the whole Love & Joy prompt with `love_joy_v51.md`.
4. Replace the whole `LoveJoyCard` class with the one in `love_joy_card_v50.py`, including `@field_validator`. It needs `from pydantic import BaseModel, Field, field_validator`.
5. Set the model for this card only to `anthropic:claude-haiku-5-5`. Leave the other cards as they are.
6. Keep the settings Aarathi used in the successful runs. Thinking was on in those runs, but we do not know the exact settings, so ask if the code does not show them.
7. Make sure that the agent allows retries. Earlier we used `retries=2`. The validator and the word limits depend on it.
8. Leave the word limits in `config`, the Fallback output and the crisis route as they are.

**How the schema works**
- The model first writes five thinking fields: `belief`, `beauty`, `wisdom`, `truth`, `joy`. Then it writes the four card fields. Keep this order, because the card is built from the thinking.
- The thinking fields have `exclude=True`, so `model_dump()` and `model_dump_json()` leave them out. They must never be shown to the app's users. Check that nothing reads them directly, for example with `card.belief`.
- `must_be_written` rejects an empty or "N/A" thinking field, so the model tries again.
- The schema reads `config.hook_words('love_joy')`, `config.EXPANDED_MIN_WORDS`, `config.EXPANDED_MAX_WORDS`, `config.practise_words('love_joy')` and `config.closing_words('love_joy')`. The `practise` text asks for a few words under the real limit, because the model once wrote 50 words when the limit was 49.

**The step is done when**
- The app starts, and a `TestModel` run fills all nine fields.
- `model_dump()` shows only the four card fields.
- An empty thinking field is rejected.
- With Aarathi's yes, one real run of a question from section 7 gives a normal card. This costs about $0.0025.

## 6. What we learned

**The main problem.** Our models **balance** two needs: "your child's needs and your needs both matter". The client **sets love, worth or joy free** from what it was tied to: "Love can be unconditional without attention being unlimited." This is our reading of the client's answers, not the client's words. Most of our failed versions came back to balance.

**What helped**
- Naming the false belief first: "Love means…", "Worth means…", "Joy means…".
- Starting from a **gift the person already has** ("being wanted by your child"), not a **need they must meet** ("he longs for you").
- Showing the thinking lines in all 15 examples. We wrote those lines. They are not the client's words.
- Asking the model to choose two principles from the client's philosophy before it writes.
- The last change, in version 51: the person's own words must support the beauty. Before it, an answer said that jealousy "reveals how deeply you care", which the person never said.

**What was tried and did not work well enough**

| Tried | Result |
| --- | --- |
| Many wording changes, versions 2 to 41, on `openai:gpt-6.1-terra` | The answers came back to balance, or turned into parenting advice. |
| Six setups on Terra: short prompt, no safety section, examples as chat messages and others | All 18 answers were balance. So the format and the safety text were not the main cause. |
| A stronger model, `openai:gpt-6.2-sol` | All 4 child answers were still about limits. It costs more. |
| Two model calls, first find and then write | Better, but 3 of 4 explanations were still balance. Aarathi wants one call. |
| Version 50 on Terra | It found the right belief, then turned the wisdom into "set a clear, kind boundary". We stopped using Terra for this card. |
| Gemini 3.8 Flash | One good child answer. It was not tested further. |

**Please do not repeat these**
- Do not ban the latest bad phrase. The fault only moves to another place.
- Do not put the client's answer to the child question into the prompt. It is our test question. If the model sees the answer, the test is worthless.
- Do not add a fixed order of principles. It would push the same wisdom into every answer.
- Do not add "include your own needs and boundaries" to the hook. It brings the balance back.

## 7. Test questions and results

None of these three questions is in the prompt.

| Question | Version | Our grade out of 50 |
| --- | --- | --- |
| "give guide me here- my child is constantly seeking for my attention.. how much every time i spend it is not suffiecient.. in the end , i shout and then only he leaves.. he never understands when i tell softly" | Prompt 50 | 44 |
| "I retired last year. Nobody needs me now. The days feel empty and long." | Prompt 51 | 42 |
| "My sister bought a big new house. Everyone is praising her. I smile, but inside I feel jealous and small." | Prompt 51 | 43 |

**These grades are ours, not the client's.** Each comes from a single run. The child question has not been run on version 51. An outside evaluation that Aarathi pasted gave the same child answer 43, and the client's own answer 47.

The client's own answer to the child question, for comparison only:

> **Hook:** There is something beautiful about being wanted by your child. But you can cherish that love without being available every moment or exhausting yourself in giving.
>
> **Explanation:** Your child may be seeking the joy of being with you, not simply more minutes of your time. Create moments of togetherness that both of you look forward to. Let your child discover that your love remains even when your attention is elsewhere.
>
> **Action:** Today, spend ten minutes playing something you both enjoy wholeheartedly. Before beginning, tell your child when you will finish and reconnect. End with affection and calmly honour that boundary, even if your child protests. Make togetherness something joyful rather than demanding.
>
> **Closing:** Love can be unconditional without attention being unlimited.

**When you read an answer, ask:**
1. Does the person see something beautiful that they could not see before?
2. Is one false belief set free, or are two needs only balanced?
3. Does the explanation add something that is not in the hook?
4. Is the action a way to live the love, and not only to control the problem?
5. Does the closing fit this problem, in one short, strong sentence?
6. Is every feeling or motive either the person's own words, or said with "may"?

**Weak points we know about, left alone until the client replies**
- The child answer gives full attention to the child, but does not say that the parent can enjoy it too.
- "Jealousy often appears when our own life feels unfinished" sounds like a counsellor, and it could hurt.
- "The smile you give your sister is love" is still a guess.
- "Your heart still has so much to give" leans on giving again, when the pain is about not being needed.

## 8. What is still open

1. **The client's review.** Aarathi has a page with the three answers and one question for the client: "Which line does not feel like Love & Joy to you?" When the reply comes, change only what it points to.
2. **The client's exact words in the examples.** Five of the 15 examples in the prompt are softer than what the client wrote. For example, the client wrote "you are not their only source of strength". Our example says "you need not be their only source of strength". The originals are in `love-joy-feedback.md`, cards 159, 161, 438, 440 and 612. The question of restoring them is **not answered**, so do not change them without a clear yes from Aarathi.
3. **The safety check.** Do it after the answers match the client's expectations, and **always before real users see the app**. Until then, keep every safety rule in the prompt and schema. Haiku has not been tested on safety messages with this version. The check should cover abuse, self-harm, danger, grief and unclear risk, and confirm that the app's crisis route works.

## 9. If you need to go back

Version 50 of the prompt is version 51 without one sentence. In section 4 of the prompt, under **beauty**, remove:

> Their own words must support it; never invent a virtue or turn a painful feeling into proof of one.

The schema stays the same.
