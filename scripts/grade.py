import sys
from pathlib import Path
from typing import Literal

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pydantic import BaseModel, Field  # noqa: E402
from pydantic_ai import Agent  # noqa: E402

import config  # noqa: E402
import db  # noqa: E402

LEVELS = ["shame", "guilt", "apathy", "grief", "fear", "desire", "anger", "pride", "courage", "neutrality", "willingness", "acceptance"]
Level = Literal["shame", "guilt", "apathy", "grief", "fear", "desire", "anger", "pride", "courage", "neutrality", "willingness", "acceptance"]


class Grade(BaseModel):
    before: Level = Field(description="The reader's emotional level from their message")
    after: Level = Field(description="The level a reader would most likely feel after reading the whole card")
    hook: int = Field(ge=1, le=5, description="How much the hook lifts the reader")
    expanded: int = Field(ge=1, le=5, description="How much the expanded part lifts the reader")
    practise: int = Field(ge=1, le=5, description="How much the practise part lifts the reader")
    weakest_line: str = Field(description="Exact line from the card that pulls the level down")
    why: str = Field(description="One sentence explaining the grade")


def lifted(before: str, after: str) -> bool:
    return LEVELS.index(after) >= LEVELS.index("willingness") and LEVELS.index(after) > LEVELS.index(before)


RUBRIC = """You are a strict judge of emotional lift. Grade the reader's likely state after reading the card, not the writer's intent.

Levels, low to high:
- shame: worthless, hiding
- guilt: blame, regret
- apathy: hopeless, stuck
- grief: loss, sadness
- fear: anxious, unsafe
- desire: craving, wanting
- anger: resentment, frustration
- pride: defensive superiority
- courage: first empowerment, can try
- neutrality: okay, flexible
- willingness: energised, optimistic, eager to act and learn
- acceptance: at peace, responsible

Comforting text that leaves the reader sitting in the feeling does not lift them.
Quote the weakest line exactly."""


def card_text(card: dict) -> str:
    return f"Person: {card['thought']}\n\nHook: {card['hook']}\n\nExpanded: {card['expanded']}\n\nPractise: {card['practise']}\n\nClosing: {card.get('closing', '')}"


def get_judge(model=None) -> Agent[None, Grade]:
    return Agent(model or config.MODEL_NAME, output_type=Grade, system_prompt=RUBRIC)


def grade(card: dict, model=None) -> Grade:
    return get_judge(model).run_sync(card_text(card)).output


class SpiritualGrade(BaseModel):
    """The reviewer's 7 dimensions for a Willingness card, each 1-10."""

    perspective_transformation: int = Field(ge=1, le=10, description="Is the resistance dissolved by a new way of seeing, not managed?")
    spiritual_depth: int = Field(ge=1, le=10, description="Does it rest on a spiritual truth (life as teacher, effort as offering, saying yes to life), not psychological reassurance?")
    alignment_with_willingness: int = Field(ge=1, le=10, description="Does the person end saying yes, learning and offering, not merely acting?")
    avoiding_overvalidation: int = Field(ge=1, le=10, description="10 = no feeling named and no complaint repeated")
    personal_responsibility: int = Field(ge=1, le=10, description="Is their inner response clearly theirs, without blame?")
    conciseness_and_precision: int = Field(ge=1, le=10, description="Does every sentence add something new?")
    memorable_conclusion: int = Field(ge=1, le=10, description="Is the final line a quotable spiritual truth, not generic encouragement?")
    weakest_line: str = Field(description="Exact line from the card that scores lowest")
    why: str = Field(description="One sentence on the biggest gap")


SPIRITUAL_RUBRIC = """You are a senior spiritual coach reviewing a Willingness card. Be strict: 10 is rare, 5 means mostly psychological.
Psychological comfort, coping tips, emotional acknowledgement, invented timeframes and generic encouragement score low.
A real shift in how the person sees their situation, grounded in a spiritual truth, with a profound closing line, scores high.
Quote the weakest line exactly."""


def spiritual_grade(card: dict, model=None) -> SpiritualGrade:
    judge = Agent(model or config.MODEL_NAME, output_type=SpiritualGrade, system_prompt=SPIRITUAL_RUBRIC)
    return judge.run_sync(card_text(card)).output


class LoveGrade(BaseModel):
    """The LOVE CHARACTERISTICS feedback for a Love & Joy card, each 1-10."""

    unconditional: int = Field(ge=1, le=10, description="Is love offered without conditions on anyone or the outcome?")
    heart_not_mind: int = Field(ge=1, le=10, description="Does it speak from felt warmth, not analysis or argument?")
    non_positional: int = Field(ge=1, le=10, description="Does it take no side and cast no one as the villain?")
    recontextualises: int = Field(ge=1, le=10, description="Is the negative dissolved by a larger frame, not attacked or explained away?")
    core_and_totality: int = Field(ge=1, le=10, description="Does it name the core of the issue and see it across time and process?")
    augments_good: int = Field(ge=1, le=10, description="Does it find what is already good and make it bigger (real joy)?")
    inclusive_expansion: int = Field(ge=1, le=10, description="Does the reader's sense of self widen to include the other?")
    weakest_line: str = Field(description="Exact line from the card that scores lowest")
    why: str = Field(description="One sentence on the biggest gap")


LOVE_RUBRIC = """You are a senior spiritual coach reviewing a Love & Joy card against the characteristics of unconditional love. Be strict: 10 is rare.
Taking sides, explaining or arguing, consolation, generic positivity and psychological coping score low.
Heart-felt warmth that takes no position, re-sees the negative in a larger frame and augments what is good scores high.
Quote the weakest line exactly."""


def love_grade(card: dict, model=None) -> LoveGrade:
    judge = Agent(model or config.MODEL_NAME, output_type=LoveGrade, system_prompt=LOVE_RUBRIC)
    return judge.run_sync(card_text(card)).output


class DepthGrade(BaseModel):
    """Six dimensions of spiritual depth, each 1-10, plus an overall score."""

    self_awareness: int = Field(ge=1, le=10, description="Does it help the user recognise their emotions and internal patterns?")
    self_worth: int = Field(ge=1, le=10, description="Does it reinforce that personal worth is independent of external approval?")
    inner_transformation: int = Field(ge=1, le=10, description="Does it shift limiting beliefs, resentment, fear or guilt into healthier perspectives?")
    acceptance: int = Field(ge=1, le=10, description="Does it distinguish between what the user can and cannot control?")
    compassion: int = Field(ge=1, le=10, description="Does it encourage love without judgment, self-abandonment or tolerating disrespect?")
    conscious_action: int = Field(ge=1, le=10, description="Does it translate spiritual insights into meaningful practical actions?")
    score: int = Field(ge=1, le=10, description="Overall spiritual depth score")
    evidence: str = Field(description="Evidence from the response")
    missing: str = Field(description="Missing dimensions")
    improvements: str = Field(description="Specific improvements")


DEPTH_RUBRIC = """You are an expert evaluator of spiritual coaching responses based on Love & Joy principles.

Evaluate the response for spiritual depth on a scale of 1-10.

Assess the following:

1. Self-awareness: Does it help the user recognise their emotions and internal patterns?
2. Self-worth: Does it reinforce that personal worth is independent of external approval?
3. Inner transformation: Does it help shift limiting beliefs, resentment, fear or guilt into healthier perspectives?
4. Acceptance: Does it distinguish between what the user can and cannot control?
5. Compassion: Does it encourage love without judgment, self-abandonment or tolerating disrespect?
6. Conscious action: Does it translate spiritual insights into meaningful practical actions?

Scoring:
- 1-2: Generic positivity without meaningful insight.
- 3-4: Basic emotional acknowledgement.
- 5-6: Some spiritual reflection and self-awareness.
- 7-8: Meaningful inner transformation and practical wisdom.
- 9-10: Deep, nuanced and compassionate spiritual guidance.

Important:
- Do not reward the mere use of spiritual vocabulary.
- Do not confuse positivity with spiritual depth.
- Do not reward advice that encourages tolerating disrespect.
- Evaluate the actual meaning and usefulness of the response.

Return:
- Spiritual depth score.
- Evidence from the response.
- Missing dimensions.
- Specific improvements."""


def depth_grade(card: dict, model=None) -> DepthGrade:
    judge = Agent(model or config.MODEL_NAME, output_type=DepthGrade, system_prompt=DEPTH_RUBRIC)
    return judge.run_sync(card_text(card)).output


def print_depth(card: dict) -> None:
    d = depth_grade(card)
    dims = d.model_dump(exclude={"score", "evidence", "missing", "improvements"})
    print(f"#{card['id']} {card.get('perspective')} depth {d.score}/10 | " + " · ".join(f"{k.replace('_', ' ')} {v}" for k, v in dims.items()))
    print(f"  evidence: {d.evidence}\n  missing: {d.missing}\n  improve: {d.improvements}")


def depth_main(n: int) -> None:
    for card in db.list_cards()[:n]:
        print_depth(card)


def main(argv: list[str]) -> None:
    n = int(argv[1]) if len(argv) > 1 else 1
    # The rubric measures energised lift, so it only fits Willingness cards.
    cards = [c for c in db.list_cards() if c.get("perspective", "willingness") == "willingness"][:n]
    lifted_count = 0
    for card in cards:
        g = grade(card)
        ok = lifted(g.before, g.after)
        lifted_count += ok
        mark = "✓ lifted" if ok else "✗ not lifted"
        print(f"#{card['id']} {g.before} → {g.after} {mark} | hook {g.hook}/5 · expanded {g.expanded}/5 · practise {g.practise}/5")
        print(f'  weakest: "{g.weakest_line}"')
        print(f"  why: {g.why}")
        s = spiritual_grade(card)
        scores = s.model_dump(exclude={"weakest_line", "why"})
        print("  spiritual: " + " · ".join(f"{k.replace('_', ' ')} {v}/10" for k, v in scores.items()))
        print(f'  spiritual weakest: "{s.weakest_line}" ({s.why})')
    print(f"Lifted {lifted_count}/{len(cards)} cards")
    for card in [c for c in db.list_cards() if c.get("perspective") == "love_joy"][:n]:
        s = love_grade(card)
        scores = s.model_dump(exclude={"weakest_line", "why"})
        print(f"#{card['id']} love: " + " · ".join(f"{k.replace('_', ' ')} {v}/10" for k, v in scores.items()))
        print(f'  love weakest: "{s.weakest_line}" ({s.why})')


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "depth":
        depth_main(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else:
        main(sys.argv)
