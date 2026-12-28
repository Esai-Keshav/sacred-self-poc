"""The Love & Joy card for test/love_joy_v63.md: see, kindness, joy, then the four parts. Test only."""

from pydantic import BaseModel, Field, field_validator

import config

HOOK, PRACTISE, CLOSING = (f(("love_joy")) for f in (config.hook_words, config.practise_words, config.closing_words))
FULL = "Always write this in full, because the card is built from it. As '{}' in section 4."
SAFETY = " In danger, as section 4 defines it, write only 'Safety first'."


class KindCard(BaseModel):
    """The Love & Joy card shows the person the kindness that is already inside their own situation."""

    see: str = Field(exclude=True, description=FULL.format("see"))
    kindness: str = Field(exclude=True, description=FULL.format("kindness") + SAFETY)
    joy: str = Field(exclude=True, description=FULL.format("joy") + SAFETY)
    hook: str = Field(
        description=f"{HOOK[0]}-{HOOK[1]} words. The Hook, from 'kindness'. In danger, as section 4 defines it, say plainly instead that they deserve safety and it is not their fault."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. The Detailed Explanation, from 'see' and 'kindness'. In grief, stay with the bond and never force joy. In danger, as section 4 defines it, never give the harm a kind meaning; give safety guidance instead, and end with 'Your safety comes first.'"
    )
    practise: str = Field(
        description=f"{PRACTISE[0]}-{PRACTISE[1]} words. The Actionable Step, from 'joy'. Do not ask the person a question unless their safety is unclear. In danger, as section 4 defines it, give one safe step towards trusted or qualified help instead."
    )
    closing: str = Field(
        description=f"{CLOSING[0]}-{CLOSING[1]} words. The Finishing Line, one sentence, from 'kindness'. In danger, as section 4 defines it, one plain sentence about their safety."
    )

    @field_validator("see", "kindness", "joy")
    @classmethod
    def written_in_full(cls, value: str, info) -> str:
        if len(value.split()) < 4 and "safety first" not in value.lower():
            raise ValueError(f"{info.field_name} is missing. Write it in full, then build the card from it.")
        return value
