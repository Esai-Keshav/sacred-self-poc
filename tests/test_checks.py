import json
import re

import pytest
from pydantic_ai import ModelRetry, UnexpectedModelBehavior
from pydantic_ai.models.test import TestModel

import agent
import config
from prompts import (
    EXAMPLES_LOVE_JOY,
    EXAMPLES_V5,
    PROMPT_DIR,
    TEACHING_SECTIONS,
    build_system_prompt,
    teachings,
)


def test_unwritten_word_raises():
    with pytest.raises(ModelRetry):
        agent.check_unwritten("Your urgency is real.", "I am pumped up with energy")


def test_unwritten_word_passes_when_person_wrote_it():
    agent.check_unwritten("Your urgency is real.", "This feels urgent to me")


@pytest.mark.parametrize("example", EXAMPLES_V5, ids=lambda e: e["thought"][:30])
def test_v5_examples_pass_checks(example):
    card = agent.Card(reflection="x", teaching="x", expanded=example["expanded"], hook=example["hook"], practise=example["practise"], closing=example["closing"])
    agent.check_hook_length(card.hook)
    agent.check_expanded(card.expanded)
    agent.check_practise(card.practise, "willingness")
    agent.check_closing(card.closing)
    agent.check_punctuation(card)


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
    lines = re.findall(r"^#### (\d+)\. ", teachings(perspective), re.M)
    assert [int(n) for n in lines] == list(range(1, 23))
    prompt = build_system_prompt(perspective)
    assert "{TEACHINGS}" not in prompt
    assert teachings(perspective) in prompt


def test_love_joy_prompt_starts_with_the_client_file():
    text = (PROMPT_DIR / "love_joy.md").read_text(encoding="utf-8").strip()
    assert build_system_prompt("love_joy").startswith(text + "\n\n## Examples")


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
        "reflection": "x", "teaching": teaching,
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
    card = agent.Card(reflection="x", teaching="x", expanded=example["expanded"], hook=example["hook"], practise=example["practise"], closing=example["closing"])
    agent.check_hook_length(card.hook)
    agent.check_expanded(card.expanded)
    agent.check_practise(card.practise, "love_joy")
    agent.check_closing(card.closing, "love_joy")
    agent.check_stock_word(f"{card.hook} {card.expanded} {card.closing}")
    agent.check_punctuation(card)
    agent.check_reassurance(f"{card.hook} {card.expanded}")
    assert card.hook in build_system_prompt("love_joy")


def _willingness_cards():
    text = (PROMPT_DIR / "willingness.md").read_text(encoding="utf-8")
    cards = []
    for chunk in re.split(r"\nPerson", text):
        fields = dict(re.findall(r"^- (hook|expanded|practise|closing): (.*(?:\n\n  .*)*)", chunk, re.MULTILINE))
        if len(fields) == 4:
            cards.append({name: value.replace("\n\n  ", "\n\n") for name, value in fields.items()})
    return cards


def test_willingness_cards_are_found():
    assert len(_willingness_cards()) == 4


@pytest.mark.parametrize("example", _willingness_cards() + EXAMPLES_V5, ids=lambda e: e["closing"][:30])
def test_willingness_examples_obey_ranges_without_slack(example):
    ranges = {
        "hook": (config.HOOK_MIN_WORDS, config.HOOK_MAX_WORDS),
        "expanded": (config.EXPANDED_MIN_WORDS, config.EXPANDED_MAX_WORDS),
        "practise": config.practise_words("willingness"),
        "closing": config.closing_words("willingness"),
    }
    for name, (low, high) in ranges.items():
        assert low <= agent.word_count(example[name]) <= high, (name, agent.word_count(example[name]))
    card = agent.Card(reflection="x", teaching="x", **{n: example[n] for n in ranges})
    agent.check_expanded(card.expanded)
    agent.check_punctuation(card)
    agent.check_stock_word(f"{card.hook} {card.expanded} {card.closing}")
    agent.check_reassurance(f"{card.hook} {card.expanded}")
    agent.check_unwritten(f"{card.hook} {card.expanded} {card.practise} {card.closing}", example.get("thought", ""))


@pytest.mark.parametrize("teaching, rejected", [("none", False), ("D-4", True)])
def test_willingness_crisis_card_skips_limits(teaching, rejected):
    words = lambda n: " ".join(["word"] * n)
    args = {
        "reflection": "x", "teaching": teaching,
        "hook": words(25), "expanded": words(40) + "; word", "practise": words(70), "closing": words(20),
    }
    model = TestModel(call_tools=[], custom_output_args=args)
    run = lambda: agent.get_agent("willingness").run_sync("I am tired", model=model)
    if rejected:
        with pytest.raises(UnexpectedModelBehavior):
            run()
    else:
        assert run().output.teaching == "none"


def _sentences(text):
    return [len(s.split()) for s in re.split(r'(?<=[.!])"?\s+|\n+', text.strip()) if s]


@pytest.mark.parametrize("example", _willingness_cards() + EXAMPLES_V5, ids=lambda e: e["closing"][:30])
def test_willingness_examples_keep_sentence_shape(example):
    hook, expanded = _sentences(example["hook"]), _sentences(example["expanded"])
    assert len(hook) == 2 and all(10 <= n <= 15 for n in hook), hook
    assert len(expanded) in (4, 5) and all(8 <= n <= 10 for n in expanded), expanded
    assert max(_sentences(example["practise"])) <= 20, _sentences(example["practise"])
