import pytest
from pydantic_ai import ModelRetry

import agent
from prompts import EXAMPLES_V5


def test_unwritten_word_raises():
    with pytest.raises(ModelRetry):
        agent.check_unwritten("Your urgency is real.", "I am pumped up with energy")


def test_unwritten_word_passes_when_person_wrote_it():
    agent.check_unwritten("Your urgency is real.", "This feels urgent to me")


@pytest.mark.parametrize("example", EXAMPLES_V5, ids=lambda e: e["thought"][:30])
def test_v5_examples_pass_checks(example):
    card = agent.Card(reflection="x", expanded=example["expanded"], hook=example["hook"], practise=example["practise"], closing=example["closing"])
    agent.check_hook_length(card.hook)
    agent.check_expanded(card.expanded)
    agent.check_practise(card.practise, "willingness")
    agent.check_closing(card.closing)
    agent.check_punctuation(card, "willingness")


def test_closing_too_long_raises():
    # 16 words: over CLOSING_MAX_WORDS (10) plus WORD_LIMIT_SLACK (5).
    with pytest.raises(ModelRetry):
        agent.check_closing("This closing line is much too long to count as one punchy sentence for any reader.")


def test_closing_within_slack_passes():
    # 13 words: over the max but within the slack, so no retry.
    agent.check_closing("This closing line is much too long to count as one punchy sentence.")
