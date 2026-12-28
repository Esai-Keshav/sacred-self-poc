"""The Love & Joy card for test/love_joy_v65.md: experience, hidden, celebrate, shift, then the four parts. Test only."""

from pydantic import BaseModel, Field

import config

HOOK, PRACTISE, CLOSING = (f("love_joy") for f in (config.hook_words, config.practise_words, config.closing_words))
THINK_FIRST = "Always write this in full, because the card is built from it. As '{}' in section 4. In danger, as section 6 defines it, write only 'Safety first'."


class ShiftCard(BaseModel):
    """A Love & Joy card gives the person a new way of seeing their own situation: a shift from what troubles them to the love and joy already inside the same experience. It speaks calmly and warmly, as to someone dearly loved."""

    # Written first; the card is built from them. exclude=True keeps them out of what the person sees.
    experience: str = Field(exclude=True, description=THINK_FIRST.format("experience"))
    hidden: str = Field(exclude=True, description=THINK_FIRST.format("hidden"))
    celebrate: str = Field(exclude=True, description=THINK_FIRST.format("celebrate"))
    shift: str = Field(
        exclude=True,
        description="The perspective shift the whole card is built from: 'Until now you saw...; now you can see...'. The same facts with a new meaning. "
        + THINK_FIRST.format("shift"),
    )

    hook: str = Field(
        description=f"{HOOK[0]}-{HOOK[1]} words. The new way of seeing, from 'shift', said warmly. Begin with what is good."
    )
    expanded: str = Field(
        description=f"{config.EXPANDED_MIN_WORDS}-{config.EXPANDED_MAX_WORDS} words. Let them feel this new view in their own life, from 'hidden'. Calm and caring. In danger, end with 'Your safety comes first.'"
    )
    practise: str = Field(
        description=f"{PRACTISE[0]}-{PRACTISE[1]} words. One loving way to live the new view, the next time they are in this experience. Do not ask the person a question unless their safety is unclear."
    )
    closing: str = Field(
        description=f"{CLOSING[0]}-{CLOSING[1]} words. The new view in one plain, loving sentence."
    )
