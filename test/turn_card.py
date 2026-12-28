"""The Love & Joy card for test/love_joy_turn.md: three hidden thinking lines, then the four parts. Test only."""

from pydantic import BaseModel, Field, field_validator

import config

HOOK, EXPANDED, PRACTISE, CLOSING = (
    config.hook_words("love_joy"),
    (config.EXPANDED_MIN_WORDS, config.EXPANDED_MAX_WORDS),
    (25, config.practise_words("love_joy")[1] - 4),
    config.closing_words("love_joy")[1],
)
SAFETY = " In abuse or danger, write only 'Safety first'."


class TurnCard(BaseModel):
    """The Love & Joy card helps the person see their own situation the way someone who lives in love and joy sees it."""

    # Written first; the card is built from them. exclude=True keeps them out of what the person sees.
    fact: str = Field(
        exclude=True,
        description="Always write this in full. As 'fact' in section 3: the one hardest fact, in the person's own words.",
    )
    seems: str = Field(
        exclude=True, description="Always write this in full. As 'seems' in section 3." + SAFETY
    )
    sees: str = Field(
        exclude=True,
        description="Always write this in full, because the whole card is built from it. As 'sees' in section 3, after its test: a new meaning of the same 'fact', not praise, a balance or advice."
        + SAFETY,
    )

    hook: str = Field(
        description=f"{HOOK[0]}-{HOOK[1]} words. The 'fact' in the light of 'sees'. In abuse or danger, say plainly instead that they deserve safety and it is not their fault."
    )
    expanded: str = Field(
        description=f"{EXPANDED[0]}-{EXPANDED[1]} words. Life seen this way. In grief, stay with the bond and never force joy. In abuse or danger, never give the harm a kind meaning; give safety guidance instead, and end with 'Your safety comes first.'"
    )
    practise: str = Field(
        description=f"{PRACTISE[0]}-{PRACTISE[1]} words, full sentences. How they meet the next hard moment. Do not ask the person a question unless their safety is unclear. In abuse or danger, give one safe step towards trusted or qualified help instead."
    )
    closing: str = Field(
        description=f"At most {CLOSING} words, one sentence. The turn in one plain line. In abuse or danger, one plain sentence about their safety."
    )

    @field_validator("fact", "seems", "sees")
    @classmethod
    def written_in_full(cls, value: str, info) -> str:
        shortest = 5 if info.field_name == "sees" else 2  # a real fact can be short: "Nobody needs me now."
        if len(value.split()) < shortest and "safety first" not in value.lower():
            raise ValueError(f"{info.field_name} is missing. Write it in full, then build the card from it.")
        return value
