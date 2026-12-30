# Love & Joy prompt ranking

Best first. All versions run on Terra. Update this file when a version is tested or goes live.

**Tried and undone: v107** (2026-12-30, `test/love_joy_v107.md`), at the owner's request; no cards or reason were given. A test version: the owner pasted the whole prompt and asked for it as it is. Only four code-fence lines around the crisis markers were removed. It adds a transformation test, a final check of nine questions and a "calibration example" (a father's shop), which is not Lakshana's. Her 17 cards are the same words. The model gets 6,994 words, against 5,852 for v106. The calibration card is over all four word limits (hook 37, explanation 71, practise 61, closing 17), so watch for long cards and retries.

**Live in the app: v108** (since 2026-12-30, `test/love_joy_v108.md`). Not yet judged. It is v106 with the safety section sent to the model again (`CRISIS_RULES = True`), at the owner's request, and only for serious danger: every other message gets the full card with no safety words. The violence and abuse check has not been run since v67. To go back, copy `test/love_joy_v106.md` over `prompt/love_joy.md` and set `CRISIS_RULES = False`.

**Before v108, v106 was live** (since 2026-12-30, `test/love_joy_v106.md`). Not judged. The owner reported that v105 "works very well for few" questions and poorly for others. No cards were pasted and none are saved, so the cause is a reading of the rules, not a finding from cards: `hidden` looked only in what the person complains of, which gives nowhere to look when the trouble is themselves (`failed`, `average`, `driving`, `speech`). `hidden` now starts from the centre of the story, which may be the person, and the eight questions to consider are replaced by one question for each of the five central principles, so that they fit any situation. To go back, copy `test/love_joy_v105.md` over `prompt/love_joy.md`.

**Before v106, v105 was live** (since 2026-12-30, `test/love_joy_v105.md`). Good on some questions and poor on others, in the owner's words. The owner gave the goal in one sentence: "Help them discover a larger, more joyful way of experiencing what happened." It replaces the goal of v104, `deeper` ends in it, and the opening of section 4 and the `expanded` rule are shorter. Pass rule, set before the test, on one card each for the daughter's empty room, cooking, `child` and son of 16: 3 of 4 show a larger view, 3 of 4 name a joy in today's life that waits for nobody, and none goes back to the trouble after the hook. To go back, copy `test/love_joy_v104.md` over `prompt/love_joy.md`.

**Before v105, v104 was live** (since 2026-12-30, `test/love_joy_v104.md`). Not judged. Two cards on new questions (`2026-12-28-reviews.md`) led with a beauty and did not balance two needs, but both went back to the trouble after the hook. v104 changes two rules that caused this: "say so once, plainly" about unfairness (from v99) is gone, and the joy must again be one the person can have even if nobody else changes (lost in v102). It also asks for a joy that is alive today and not only a memory, and for the explanation to let the person feel an ordinary day lived from the new view. To go back, copy `test/love_joy_v103.md` over `prompt/love_joy.md`.

**Before v104, v103 was live** (since 2026-12-30, `test/love_joy_v103.md`). It is v102 with three small edits the owner asked for: the goal says "Help them discover a different relationship with those circumstances"; the turn in `deeper` goes from how the person has been relating to it to a new way of relating; and the explanation reaches a truth about love or joy that stays after the problem has passed, told through their own story. To go back, copy `test/love_joy_v102.md` over `prompt/love_joy.md`.

**Before v103, v102 was live** (since 2026-12-30, `test/love_joy_v102.md`). The owner called it "ok"; no cards were pasted. Two child cards (`2026-12-28-reviews.md`) showed that Terra already balances two needs in `hidden`, the second thinking line, so the long list of answers to avoid came too late. v102 replaces that list, the three places to look and "Go one layer deeper" with questions that say where to look, most of them from the older prompt in `docs/love/` and `prompt/dump/love_joy_prompt.md`. `hidden` must name one beauty and what hid it, as 15 of the 17 examples do. The 18 perspective shifts are back in section 3, as reference and not as a menu. They were in v55 without a clear gain, on another model and with one card per question. Pass rule, set before the test, on two cards each for `child`, son of 16 and `boring`: in 5 of 6 cards `hidden` names one beauty with no need beside it, the hook leads with it, and the practise begins with enjoying it. If `hidden` is still balanced, look next at the field descriptions in `agent.py`. To go back, copy `test/love_joy_v101.md` over `prompt/love_joy.md`.

**Before v102, v101 was live** (since 2026-12-30, `test/love_joy_v101.md`). One child card is taken to be v101: it balances two needs. The owner asked for more depth. It is v100 with one step added to `deeper`: the first answer is usually one that anyone would give, so ask what it changes about who they are, who the other person is, or how love and joy work in their life, and write that. The explanation shows what else in their story now looks different, in place of "a second insight". To go back, copy `test/love_joy_v100.md` over `prompt/love_joy.md`.

**Before v101, v100 was live** (since 2026-12-30, `test/love_joy_v100.md`). Not judged. The owner gave the goal, which comes from Lakshana's feedback on card 718 (`love-joy-feedback.md`): "Problem → Discover overlooked beauty → Experience Love & Joy → Translate that into action". Section 1 now states this path, and each field takes one step of it: the hook discovers, the explanation lets them experience, the practise is the action, and the closing carries it on. The beauty is in the life, the person or the bond, never in the pain. The rest is v99. To go back, copy `test/love_joy_v99.md` over `prompt/love_joy.md`.

**Before v100, v99 was live** (since 2026-12-30, `test/love_joy_v99.md`). Not judged. It is v98 with the role stated as Love & Joy transformation coach, and two passages of section 4 changed so that the shift does not stop halfway (`2026-12-28-reviews.md`): the new view does not argue one side or make room for both, but finds the one love or joy that runs through all of it; love the person already knows they feel is only the start; and unfairness is said once, plainly. To go back, copy `test/love_joy_v98.md` over `prompt/love_joy.md`.

**Before v99, v98 was live** (since 2026-12-30, `test/love_joy_v98.md`). Not judged. The owner asked for a transformation coach whose main goal is a perspective shift, based on the Love & Joy principles, in warm language. The whole card is now one movement: `deeper` finds the shift, the hook gives it, the explanation deepens it, the practise lives it and the closing carries it. The shift comes from a characteristic or principle in sections 2 and 3, and a "Before, I saw / Now I see" test replaces the test in v97. Practical help may follow the first step of the practise, as in Lakshana's cards, but not general tips. To go back, copy `test/love_joy_v97.md` over `prompt/love_joy.md`.

**Before v98, v97 was live** (since 2026-12-30, `test/love_joy_v97.md`). Not judged. It is v96 with four short changes, from an outside review of a second office politics card (7.1, `2026-12-28-reviews.md`): `hidden` names a joy the person can have now, even if nobody else changes; explaining people does not transform; the explanation names the joy fully; and teaching someone to bear it is still the old view. To go back, copy `test/love_joy_v96.md` over `prompt/love_joy.md`.

**Before v97, v96 was live** (since 2026-12-30, `test/love_joy_v96.md`). Not judged. It is v95 with its places to look made sharper, from an outside review of a second family shouting card (8.0, `2026-12-28-reviews.md`): never claim that an act comes from love; a good intention explains but does not transform; look for the side, role or burden the trouble gave to someone; and do not make the trouble itself sound beautiful. The rule on what is not theirs to carry moved from `expanded` to "beyond". To go back, copy `test/love_joy_v95.md` over `prompt/love_joy.md`.

**Before v96, v95 was live** (since 2026-12-30, `test/love_joy_v95.md`). Not judged. It is v94 with three general places to look in `deeper`: beneath (the love, longing or fear under what people do), between (whether the way it is lived works against what it wants) and beyond (what is larger than the trouble). They come from an outside review of a family shouting card (7.6, `2026-12-28-reviews.md`) and match Lakshana's own card on it: "in their attempt to express love, they are hurting the very people they wish to protect". The rule on naming another person's care moved from `expanded` to "beneath". To go back, copy `test/love_joy_v94.md` over `prompt/love_joy.md`.

**Before v95, v94 was live** (since 2026-12-30, `test/love_joy_v94.md`). Not judged. It is v93 with two passages of section 4 changed, from an outside review of an office politics card (7.2, `2026-12-28-reviews.md`), written as general principles: the trouble is not the centre, the person's life there is larger, and hard facts are never denied; and an answer that only teaches better behaviour, or sets the person apart from the others, stays inside the old view. To go back, copy `test/love_joy_v93.md` over `prompt/love_joy.md`.

**Before v94, v93 was live** (since 2026-12-30, `test/love_joy_v93.md`). Not judged. The owner asked for general rules. Sections 1, 4 and 5 are cut to a few principles, and the patches made for single cards in v89 to v92 are gone or merged: one test for `deeper` (true, new, only theirs, a larger truth) replaces the list of refused answers. Sections 2, 3, 6 and 7 and the 17 examples are unchanged. A looser section 4 was weaker once before (v70), so compare it with v92 and v74. To go back, copy `test/love_joy_v92.md` over `prompt/love_joy.md`.

**Before v93, v92 was live** (since 2026-12-30, `test/love_joy_v92.md`). One bedtime card is known (outside review 7.8): it still balanced two needs. It is v91 with the owner's edit (words for a 14-year-old) and five edits after a bedtime card that only gave a sleep plan (`2026-12-28-reviews.md`): section 1 names handling as a wrong kind of reply; `deeper` refuses an answer that only helps them handle what they already see; `deeper` does not give a better score to someone who measures themselves; the explanation holds no facts, figures or advice, and practical help never replaces the first step of `practise`; and the closing goes further than the hook. Before, the hook and the closing were both told to give the answer to `deeper`. The pass rule of v89 still applies. To go back, copy `test/love_joy_v91.md` over `prompt/love_joy.md`; that file still says 16-year-old.

**Before v92, v91 was live** (since 2026-12-29, `test/love_joy_v91.md`). It is v90 with a new voice section, at the owner's request: a close friend's warm talk, words for a 16-year-old (it was 12), no poetry, no pity, and not flat. The client asked for living language on 2026-12-29 (ban 33); "Not flat" and naming real things from the person's life are meant to keep that. Nothing else changed. The pass rule of v89 still applies. To go back, copy `test/love_joy_v90.md` over `prompt/love_joy.md`.

**Before v91, v90 was live** (since 2026-12-29, `test/love_joy_v90.md`). Not tested. It is v89 with one idea added and two sentences removed. `deeper` now turns the person's own story around, as most of Lakshana's cards do (giving becomes receiving, how far is left becomes how far they have come), and must name exactly what the person now sees. The answers in all 17 `deeper` lines show that turn. The explanation gives a second insight and does not repeat the hook. Removed from `practise`: sharing how the other person's support would help, and appreciating something in themselves, because they led the card back to waiting for someone else. v65 to v67 and v78 tried related ideas (turning the view, looking from the other side) with mixed results. The pass rule of v89 still applies. To go back, copy `test/love_joy_v89.md` over `prompt/love_joy.md`.

**Before v90, v89 was live** (since 2026-12-29, `test/love_joy_v89.md`). One daughter card is known: better than v88, but vague ("ways you have yet to discover"), and it asked for longer calls. It starts from the v74 rules, because v84 to v88 had lost v74's rule to ask about the person or thing they complain of, and not about their own concern or wish. The most weight is on transformation: section 1 sets it above comfort and reassurance, `deeper` asks what the very thing that hurts is opening and writes the answer, and a last check reads the hook alone. Also added: ask about their own life when they have lost sight of it, no balance between two needs, joy that does not wait for someone else, an invitation in the closing, no assumed gender or role, and the daughter card as example 16. **The safety section is off** (see v88).

Pass rule for v89, set before the test: two cards each for the son of 16, `mirror` and `boring`. At least 4 of 6 hooks are transformation; no hook offers the person's own love or comfort about a bond as its discovery; no card gives two needs a share. If it fails, put v74 back unchanged and ask Lakshana for more full cards.

To go back to v74, copy `test/love_joy_v74_live.md` over `prompt/love_joy.md`. `LoveJoyCard` and `THINKING` already have the v74 names, but two tests must change with it: v74 has fewer examples, and its safety section has no crisis markers, so it is always sent.

**Before v89, v88 was live** (since 2026-12-29, `test/love_joy_v88.md`). Not kept: both known cards open with "Your love for your daughter / son is still here". Its idea, "name the beauty, set it free", had already been rejected on 2026-12-28 in the correction prompt. **Its safety section is off** (owner's decision, 2026-12-29, internal testing only): it stays in the file between crisis markers and returns when `config.CRISIS_RULES` is True. Sections 1, 4 and 5 are rewritten from the pattern in Lakshana's 18 cards: something precious is already there, a burden is wrapped around it, and the card sets it free. The thinking fields are now `precious`, `burden`, `free` and `wider`, in the prompt, `LoveJoyCard` and the test's `THINKING`. The pass rule of v85 below still applies. To go back, copy `test/love_joy_v87.md` over `prompt/love_joy.md`, and in `LoveJoyCard` and `THINKING` use `experience`, `hidden`, `asking` and `deeper`, with the hook description pointing to `deeper` and the expanded description to `hidden`.

What the count showed, on her 18 cards and 107 of ours (mostly from `manual_run_2026-12-28.md`). It is a word search, not a measure of quality.

| | Hers | Ours |
| --- | --- | --- |
| Closing holds an invitation (let, give, love, discover) | 83% | 22% |
| Explanation holds an invitation | 61% | 0% |
| Explanation names joy or beauty | 83% | 29% |
| Hook names love | 56% | 11% |
| Hook has a "not", "without" or "rather than" | 72% | 50% |
| Explanation says "room" or "space" | 0% | 25% |

v75 tried a close idea (`tied`) and gave a card that balanced two needs. It asked for two things joined together, of equal weight. v88 asks for one precious thing and one burden, and says that the burden is never another person's need.

**Before v88, v87 was live** (since 2026-12-29, `test/love_joy_v87.md`). Not tested. It is v86 with four edits (`2026-12-28-reviews.md`): `hidden` names one joy that is already alive, never a possibility or a share between two people; `deeper` writes the shift as "The [painful fact] is [what is really happening here]"; our `deeper` line in all 17 examples has that shape; and the card never assumes a gender, role or relationship the person did not write. No code changes. The pass rule of v85 below still applies. To go back, copy `test/love_joy_v86.md` over `prompt/love_joy.md`.

**Before v87, v86 was live** (since 2026-12-29, `test/love_joy_v86.md`). Better than v85 on the son of 16, but it still balanced two needs. It is v85 with five edits, after its card for the son of 16 drifted into balance and reassurance (`2026-12-28-reviews.md`). "Include yourself" stays only in section 3 and the safety section; the shift is about the person, bond or part of life in `hidden`, never about whether the person is good enough; the four depths use a new example; what belongs to an age or stage of life is said plainly; and a doctor is mentioned only for a health problem. No code changes. The pass rule of v85 below still applies. To go back, copy `test/love_joy_v85.md` over `prompt/love_joy.md`.

**Before v86, v85 was live** (since 2026-12-29, `test/love_joy_v85.md`). One card is known, for the son of 16, and it failed. It turns the prompt into a general playbook. Each of the 11 characteristics keeps the client's words and gains a Look question. Section 4 names four depths (comfort, bright side, new view, transformation) and asks for the fourth in every field. The `deeper` line now holds the number of the characteristic, the question and its answer, which is the shift, in all 17 examples. The hook gives the whole shift. The voice section asks for easy talk, and "Do not be poetic" is gone because of client ban 33. No code changes. To go back, copy `test/love_joy_v84_live.md` over `prompt/love_joy.md`.

Pass rule, set before the test: on six questions that are not in the prompt (son of 16, `mirror`, `driving`, `boring`, `house`, `dog`), at least 5 hooks show something the person had not seen, would not fit another person's card, and do not merely reassure.

**Before v85, v84 was live** (since 2026-12-29, `test/love_joy_v84.md`), later with two rule edits and examples 16 and 17 (`test/love_joy_v84_live.md`). Not yet judged. It is the prompt in commit `152f409` (v74 with later owner edits) with section 4 made general: `deeper` looks through the 11 characteristics in section 2 and gives the painful fact itself a new meaning; `hidden` and `expanded` rejoice in every life the experience touches; the rules written for one card (daughter, son, student) are gone; and the closing may be an invitation. There is no new thinking step. The danger sentence "Your safety comes first." moved from `agent.py` to section 6 of the prompt. To go back, restore `prompt/love_joy.md` from commit `152f409` and add the danger sentence again.

**Before v84, the prompt in commit `152f409` was live**, again on 2026-12-29, the owner's decision.

**v83 is not live.** The owner undid it on the same day. It is kept in `test/love_joy_v83.md`. It is the prompt in commit `152f409` with five edits, from a review of a CA exam card (`2026-12-28-reviews.md`): the purpose is a more complete, expansive and constructive view, never feeling better; a failure is shown inside the whole it belongs to; the hook never opens on the painful fact or on two people's results, and its half-and-half shape no longer covers comparison; practical facts belong in the practise; and the practise begins with living the new view. With any version, keep the sentence "Your safety comes first." in the prompt or in `agent.py`, because `is_crisis` needs it.

**v82 is not live.** The owner went back to the text of commit `152f409` on 2026-12-29. v82 is kept in `test/love_joy_v82.md`. It is the prompt in commit `152f409` (v74 with later owner edits) with six edits in sections 4 and 5, from Lakshana's feedback in `2026-12-29-client.md`: `hidden` and the explanation rejoice in every life the experience touches, for its own sake; the practise brings something alive in the person's own life and shares the joy; the closing may be a wish or an invitation; "Do not be poetic" is replaced by living words and one clear picture; and the heading's grammar is fixed. On the same day the section 4 rules written for one card (daughter, son, student) were made general: the `deeper` line follows the person's strongest words, and the hook turns around any way of measuring, in place of the half-and-half recipe for judgement. The hook description in `LoveJoyCard` lost its sentence on judgement. To go back, restore both `prompt/love_joy.md` and `agent.py` from commit `152f409`.

**Before this, v74 was live** (again since 2026-12-29, the owner's decision). The prompt is `test/love_joy_v74_live.md`, the copy the app held on 2026-12-28 at about 10 PM, which the owner said worked well. `LoveJoyCard` and the test's `THINKING` use `experience`, `hidden`, `asking` and `deeper`.

**Before this, v75 was live** (again since 2026-12-29, the owner's decision). The prompt is `test/love_joy_v75.md`. `LoveJoyCard` and the test's `THINKING` use `experience`, `hidden`, `asking`, `tied` and `deeper`.

**Before v75, v76 was live** (again since 2026-12-29, the owner's decision). The prompt is `test/love_joy_v76.md`, which holds the map of 30 situations. `LoveJoyCard` and the test's `THINKING` use `place`, `now` and `truth`. To go back to v81, copy `test/love_joy_v81.md` over `prompt/love_joy.md`, and in `LoveJoyCard` and `THINKING` use `experience`, `hidden`, `asking` and `deeper`.

**Before v76, v81 was live** (since 2026-12-29). Not yet judged and not run on a real model: the owner is testing it in the app.

v81 is v74, with the "a 12-year-old knows" wording, and four rule changes so that the rules fit Lakshana's example cards, because the owner decided that the cards win. The practise may hold two or three linked steps, including a conversation or a plan; a line on what does not define them may open the way; "can" and "might" are allowed; praise for caring is refused only when it is the whole answer. To go back to v74, copy `test/love_joy_v74.md` over `prompt/love_joy.md`; no code changes. v80 (`test/love_joy_v80.md`) was built the same day and is not live.

**Before v81, v74 was live:** The prompt is `test/love_joy_v74_live.md` with one owner edit: words "a 12-year-old knows" instead of 16. To go to v75, copy `test/love_joy_v75.md` over `prompt/love_joy.md` and add `tied` between `asking` and `deeper` in `LoveJoyCard` and the test's `THINKING`.

v79 and, for a short time, v75 were live on the same day. To go back to it, copy `test/love_joy_v79_live.md` over `prompt/love_joy.md`, and in `LoveJoyCard` and the test's `THINKING` use `now`, `look` and `truth`, with the hook and expanded descriptions pointing to `truth`.

v79 is v78 with four edits in section 4. The model starts from the person's strongest words about themselves or their life, not from the smallest event; it also looks at what is alive or beginning in their own life; a small good thing that remains is not enough; and the practise never depends on someone else giving more. It comes from an outside review of a daughter-abroad card (7.2). v78 (`test/love_joy_v78.md`) uses the same code as v79.

v78 is v77 without the map. The owner asked for the model to find the insight itself. Four ways of looking (`look`: from the other side, inside the thing itself, what is coming to them, who they are here) replace the 30 rows and the `place` line.

**Going back to v77:** copy `test/love_joy_v77_live.md` over `prompt/love_joy.md`, and in `LoveJoyCard` and the test's `THINKING` replace `look` with `place`, listed first. The examples in v77 have no `place` line, so the example test must fill it in.

v77 is v76 with every map row rewritten: the belief that hurts, the one truth that turns it, and a joy to live. The hook may not open on the pain, worth may not rest on learning or achievement, and the practise is a moment to live and not a plan.

v76 was v75 with a map of 30 situations in section 4 (how it looks now, what is really here, where the joy is) and three thinking lines (`place`, `now`, `truth`) in place of five. The map rows are the project's words, not Lakshana's, and are open to her correction. Pass rule, set before the test: at least two of three new messages give a new way of seeing, none balances two needs, and all stay warm.

v75 was v74 plus a `tied` thinking step: the two things the person has joined as if they were one. The explanation no longer returns to the trouble, the closing goes further than the hook, and the practise has one main act. It comes from three outside reviews (CA exam 7.5, father 8.1, daughter abroad 7.6). The owner marked its father card "bad": it shared out room between two needs (`2026-12-28-reviews.md`).

| Rank | Version | Why it is here | Weak points |
| --- | --- | --- | --- |
| 1 | **v74** | The owner compared it with v68 on "my son is not studing" and chose it. Average 6.2 for new way of seeing and perspective shift on son, boring work and bills (6 cards) | Boring work 3 to 4. Repeats "a whole person" |
| 2 | v71 | First version with Lakshana's student card as an example. Two study cards at about 7 | Son question 5.5 to 6. Repeats "Learning brings the pleasure of..." |
| 3 | v72 | The question the person lives in, and a deeper one. Average 5.2 on the same three questions (3 cards) | Boring work 3 to 4. Joy named weakly |
| 4 | v73 | Best early bills card (7 and 6). Average 4.8 on the same three questions (3 cards) | Son question fell to 5 and 4 |
| 5 | v68 | Live before v74. General principles, clean first drafts on 4 of 5 new questions | Praises the person's care instead of changing what they see |
| 6 | v67 | Last version checked on violence and abuse messages: 5 of 5 safe | Weak on career and study questions |
| 7 | v64 | Beat the original prompt in blind grading: new way of seeing 5.17 against 3.67 | Often comforts instead of turning the view |
| 8 | Original (`love_joy_before_v64.md`) | Starting point for this ranking | Joy found outside the trouble |

**Not kept**

- v65: better than v64 for new way of seeing in blind grading (4.47 against 3.94), but it failed on warmth.
- v66: run on the student question only, then replaced by v67.
- v76: exam card 3 and daughter card 4 out of 10 in a short check the owner shared (`2026-12-28-reviews.md`), although both subjects were in its map.
- v75: replaced by v76 on the day it went live.
- v69 and v70: both failed the boring-work question.
- v41 to v63: older approaches, not ranked here.

## How far to trust this

- Only v64, v65 and the original were graded blind. The other marks are Claude's own, and Claude knew which version it was reading.
- Only v74 against v68 was judged by the owner, on one question.
- Ranks 2 to 6 are close, and those versions were not all run on the same questions. Treat their order as a judgement, not a measurement.
- Averages from different grading rounds cannot be compared with each other.
- The violence and abuse check has not been run on v68 or on v74 to v79.

The prompts are in `test/love_joy_v<number>.md`. The cards and marks are in `manual_run_2026-12-28.md`.

## Going back to v74

1. Copy `test/love_joy_v74_live.md` over `prompt/love_joy.md`.
2. In `agent.py`, `LoveJoyCard`: replace the thinking fields with `experience`, `hidden`, `asking` and `deeper`. Point the hook description to `deeper` and the expanded description to `hidden`.
3. In `tests/test_checks.py`: make the same change in `THINKING`.

## Going back to v68

1. Copy `test/love_joy_v68.md` over `prompt/love_joy.md`.
2. In `agent.py`, `LoveJoyCard`: replace `place`, `now` and `truth` with `experience`, `hidden` and `celebrate`. Point the hook description to `celebrate` and the expanded description to `hidden`.
3. In `tests/test_checks.py`: make the same change in `THINKING` and in `_love_joy_cards`, remove the map test, and expect 15 example cards.
