"""The Love & Joy card for test/love_joy_v64.md: experience, hidden, celebrate, then the four parts. Test only."""

from pydantic import BaseModel, Field, field_validator

import config

HOOK, PRACTISE, CLOSING = (f("love_joy") for f in (config.hook_words, config.practise_words, config.closing_words))
FULL = "Always write this in full, because the card is built from it. As '{}' in section 4. In danger, as section 6 defines it, write only 'Safety first'."


class HiddenJoyCard(BaseModel):
    """The Love & Joy card helps the person discover the joy that their trouble has overshadowed within the experience itself."""

    # Written first; the card is built from them. exclude=True keeps them out of what the person sees.
    experience: str = Field(exclude=True, description=FULL.format("experience"))
    hidden: str = Field(exclude=True, description=FULL.format("hidden"))
    celebrate: str = Field(exclude=True, description=FULL.format("celebrate"))

    hook: str = Field(description=f"{HOOK[0]}-{HOOK[1]} words. From 'celebrate'.")
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. From 'hidden'. In danger, end with 'Your safety comes first.'"
    )
    practise: str = Field(
        description=f"{PRACTISE[0]}-{PRACTISE[1]} words. Do not ask the person a question unless their safety is unclear."
    )
    closing: str = Field(description=f"{CLOSING[0]}-{CLOSING[1]} words, one sentence.")

    @field_validator("experience", "hidden", "celebrate")
    @classmethod
    def written_in_full(cls, value: str, info) -> str:
        if len(value.split()) < 4 and "safety first" not in value.lower():
            raise ValueError(f"{info.field_name} is missing. Write it in full, then build the card from it.")
        return value
