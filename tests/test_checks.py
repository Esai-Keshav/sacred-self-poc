import pytest
from pydantic_ai import ModelRetry

import agent
import config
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
    with pytest.raises(ModelRetry):
        agent.check_closing("word " * (config.CLOSING_MAX_WORDS + config.WORD_LIMIT_SLACK + 1))


def test_closing_two_sentences_pass():
    agent.check_closing("A peaceful day does not need your way. It needs your willingness.")


def test_closing_three_sentences_raise():
    with pytest.raises(ModelRetry):
        agent.check_closing("Love is here. Love is wide. Love is yours.")
