import json

import pytest
from pydantic_ai import ModelRetry, UnexpectedModelBehavior
from pydantic_ai.models.test import TestModel

import agent
import config
from prompts import EXAMPLES_LOVE_JOY, EXAMPLES_V5, TEACHING_SECTIONS, build_system_prompt, teachings


def test_unwritten_word_raises():
    with pytest.raises(ModelRetry):
        agent.check_unwritten("Your urgency is real.", "I am pumped up with energy")


def test_unwritten_word_passes_when_person_wrote_it():
    agent.check_unwritten("Your urgency is real.", "This feels urgent to me")


@pytest.mark.parametrize("example", EXAMPLES_V5, ids=lambda e: e["thought"][:30])
def test_v5_examples_pass_checks(example):
    card = agent.Card(reflection="x", level="Fear", response_level="Willingness", teaching="x", expanded=example["expanded"], hook=example["hook"], practise=example["practise"], closing=example["closing"])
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


@pytest.mark.parametrize("perspective", list(TEACHING_SECTIONS))
def test_all_teachings_reach_the_prompt(perspective):
    entries = teachings(perspective).split("\n#### ")[1:]
    assert [int(e.split(".")[0]) for e in entries] == list(range(1, 23))
    for entry in entries:
        for field in ("Teaching:", "Pick when:", "Voice:", "Not for:", "Source:"):
            assert field in entry, (entry.splitlines()[0], field)
    prompt = build_system_prompt(perspective)
    assert "{TEACHINGS}" not in prompt
    assert all(e.splitlines()[0] in prompt for e in entries)


def test_love_joy_has_no_willingness_voice():
    prompt = build_system_prompt("love_joy")
    for text in ("Her way of seeing", "Lift is how the insight is delivered", "across a table", "full energy and certainty", "A Willingness card should speak from"):
        assert text not in prompt, text
    assert "A Willingness card" not in json.dumps(agent.LoveJoyCard.model_json_schema())



@pytest.mark.parametrize(
    "check, limit",
    [(agent.check_closing, 9), (agent.check_practise, 49)],
)
def test_love_joy_limits_are_hard(check, limit):
    check("word " * limit, "love_joy")
    with pytest.raises(ModelRetry):
        check("word " * (limit + 1), "love_joy")


def _run_love_joy(teaching):
    words = lambda n: " ".join(["word"] * n)
    args = {
        "reflection": "x", "level": "Fear", "response_level": "Love", "teaching": teaching,
        "hook": words(25), "expanded": words(40), "practise": words(55), "closing": words(14),
    }
    model = TestModel(call_tools=[], custom_output_args=args)
    return agent.get_agent("love_joy").run_sync("I am tired", model=model)


def test_love_joy_crisis_card_skips_hard_limits():
    assert _run_love_joy("none").output.teaching == "none"


def test_love_joy_normal_card_over_limit_is_rejected():
    with pytest.raises(UnexpectedModelBehavior):
        _run_love_joy("Shift 2: Jealousy")


def test_willingness_limits_keep_slack():
    agent.check_closing("word " * (config.CLOSING_MAX_WORDS + config.WORD_LIMIT_SLACK), "willingness")
    agent.check_practise("word " * (config.practise_words("willingness")[1] + config.WORD_LIMIT_SLACK), "willingness")


@pytest.mark.parametrize("example", EXAMPLES_LOVE_JOY, ids=lambda e: e["thought"][:30])
def test_love_joy_examples_pass_checks(example):
    card = agent.Card(reflection="x", level="Fear", response_level="Love", teaching="x", expanded=example["expanded"], hook=example["hook"], practise=example["practise"], closing=example["closing"])
    agent.check_hook_length(card.hook)
    agent.check_expanded(card.expanded)
    agent.check_practise(card.practise, "love_joy")
    agent.check_closing(card.closing, "love_joy")
    agent.check_stock_word(f"{card.hook} {card.expanded} {card.closing}")
    agent.check_punctuation(card, "love_joy")
    agent.check_reassurance(f"{card.hook} {card.expanded}")
    assert card.hook in build_system_prompt("love_joy")
