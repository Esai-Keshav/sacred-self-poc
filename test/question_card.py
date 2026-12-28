"""The Love & Joy card for test/love_joy_v72.md: experience, hidden, asking, deeper, then the four parts. Test only."""

from pydantic import BaseModel, Field, field_validator

import config
from hidden_joy_card import CLOSING, FULL, HOOK, PRACTISE


class QuestionCard(BaseModel):
    """The Love & Joy card moves the person from the question they live in to a deeper one, whose answer is the joy already within the experience itself."""

    # Written first; the card is built from them. exclude=True keeps them out of what the person sees.
    experience: str = Field(exclude=True, description=FULL.format("experience"))
    hidden: str = Field(exclude=True, description=FULL.format("hidden"))
    asking: str = Field(exclude=True, description=FULL.format("asking"))
    deeper: str = Field(exclude=True, description=FULL.format("deeper"))

    hook: str = Field(description=f"{HOOK[0]}-{HOOK[1]} words. The answer to 'deeper'.")
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. From 'hidden'. In danger, end with 'Your safety comes first.'"
    )
    practise: str = Field(
        description=f"{PRACTISE[0]}-{PRACTISE[1]} words. Do not ask the person a question unless their safety is unclear."
    )
    closing: str = Field(description=f"{CLOSING[0]}-{CLOSING[1]} words, one sentence.")

    @field_validator("experience", "hidden", "asking", "deeper")
    @classmethod
    def written_in_full(cls, value: str, info) -> str:
        if len(value.split()) < 4 and "safety first" not in value.lower():
            raise ValueError(f"{info.field_name} is missing. Write it in full, then build the card from it.")
        return value
