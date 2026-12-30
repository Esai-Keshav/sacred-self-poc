import json
import re
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from pydantic_ai import ModelRetry, UnexpectedModelBehavior, models
from pydantic_ai.models.test import TestModel

import agent
import config
import ui
from prompts import PROMPT_DIR, PROMPT_FILES, build_system_prompt

models.ALLOW_MODEL_REQUESTS = False  # a test must never call a paid model


def test_unwritten_word_raises():
    with pytest.raises(ModelRetry):
        agent.check_unwritten("Your urgency is real.", "I am pumped up with energy")


def test_unwritten_word_passes_when_person_wrote_it():
    agent.check_unwritten("Your urgency is real.", "This feels urgent to me")


@pytest.mark.parametrize("plan", ["Not provided.", "Reality: tired. Beneath: none. Teaching: 9."])
def test_skipped_plan_raises(plan):
    with pytest.raises(ModelRetry):
        agent.check_plan(plan)


def test_invented_timeframe_raises():
    with pytest.raises(ModelRetry):
        agent.check_timeframe("Schedule a weekly ten-minute walk.", "I keep quitting my class")


def test_timeframe_the_person_wrote_passes():
    agent.check_timeframe("Use the 2 weeks to rest.", "I am off for 2 weeks")


def test_closing_too_long_raises():
    with pytest.raises(ModelRetry):
        agent.check_closing("word " * (config.CLOSING_MAX_WORDS + config.WORD_LIMIT_SLACK + 1))


def test_closing_two_sentences_pass():
    agent.check_closing("A peaceful day does not need your way. It needs your willingness.")


def test_closing_three_sentences_raise():
    with pytest.raises(ModelRetry):
        agent.check_closing("Love is here. Love is wide. Love is yours.")


def test_all_teachings_reach_the_prompt():
    numbers = re.findall(r"^\| (\d+) \| \*\*", build_system_prompt("willingness"), re.M)
    assert [int(n) for n in numbers] == list(range(1, 23))


def test_all_underneath_insights_reach_the_thinking_section():
    thinking = build_system_prompt("willingness").split("# 3. Think first")[1].split("# 4. Teachings")[0]
    numbers = re.findall(r"^\| (\d+) \| [^|]+ \| [^|]+ \|$", thinking, re.M)
    assert [int(n) for n in numbers] == list(range(1, 26))


@pytest.mark.parametrize("crisis", [True, False])
def test_willingness_reason_prompt_is_complete(monkeypatch, crisis):
    monkeypatch.setattr(config, "CRISIS_RULES", crisis)
    prompt = build_system_prompt("willingness")
    assert ("# 8. Crisis" in prompt) is crisis
    assert ("crisis" in prompt.lower()) is crisis  # nothing points at a section that was left out
    assert "<!--" not in prompt and not re.search(r"\{[A-Z_]+\}", prompt)
    assert "# 10. Final check" in prompt
    assert "Love & Joy" not in prompt


def test_every_perspective_has_its_own_file():
    assert set(PROMPT_FILES) == set(config.PERSPECTIVES)
    assert all((PROMPT_DIR / name).is_file() for name in PROMPT_FILES.values())


def test_a_saved_reason_card_still_renders(monkeypatch):
    shown = []
    monkeypatch.setattr(ui, "st", MagicMock(caption=shown.append))
    ui.render_card({"perspective": "reason", "hook": "h", "expanded": "e", "practise": "p"})
    assert shown == ["Reason"]


@pytest.mark.parametrize("crisis", [True, False])
def test_love_joy_safety_section_follows_the_setting(monkeypatch, crisis):
    monkeypatch.setattr(config, "CRISIS_RULES", crisis)
    prompt = build_system_prompt("love_joy")
    assert ("# 6. Safety" in prompt) == crisis
    assert ("Your safety comes first." in prompt) == crisis
    assert "<!--" not in prompt
    assert "# 5. Voice" in prompt and "# 7. Output" in prompt and "# 8. Examples" in prompt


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


# The hidden thinking fields, which every Love & Joy card must fill.
THINKING = dict.fromkeys(("experience", "hidden", "asking", "deeper"), "word")


def _run_love_joy(ending):
    words = lambda n: " ".join(["word"] * n)
    args = {
        **THINKING,
        "hook": words(25), "expanded": words(40) + ending, "practise": words(55), "closing": words(14),
    }
    model = TestModel(call_tools=[], custom_output_args=args)
    return agent.get_agent("love_joy").run_sync("I am tired", model=model)


def test_love_joy_crisis_card_skips_hard_limits():
    assert agent.is_crisis(_run_love_joy(" Your safety comes first.").output)


@pytest.mark.parametrize("field", ["hook", "expanded", "practise", "closing"])
def test_love_joy_crisis_line_counts_in_any_field(field):
    fields = {**THINKING, **dict.fromkeys(("hook", "expanded", "practise", "closing"), "x")}
    assert not agent.is_crisis(agent.LoveJoyCard(**fields))
    assert agent.is_crisis(agent.LoveJoyCard(**{**fields, field: "Your safety comes first."}))


def test_love_joy_normal_card_over_limit_is_rejected():
    with pytest.raises(UnexpectedModelBehavior):
        _run_love_joy("")


def test_willingness_limits_keep_slack():
    agent.check_closing("word " * (config.CLOSING_MAX_WORDS + config.WORD_LIMIT_SLACK), "willingness")
    agent.check_practise("word " * (config.practise_words("willingness")[1] + config.WORD_LIMIT_SLACK), "willingness")


def _love_joy_cards():
    text = (PROMPT_DIR / "love_joy.md").read_text(encoding="utf-8")
    fields = (*THINKING, "hook", "expanded", "practise", "closing")
    pattern = r"\n".join(rf"- {name}: (.*)" for name in fields)
    return [dict(zip(fields, found)) for found in re.findall(pattern, text)]


def test_love_joy_cards_are_found():
    assert len(_love_joy_cards()) == 17


@pytest.mark.parametrize("example", _love_joy_cards(), ids=lambda e: e["closing"][:30])
def test_love_joy_examples_pass_checks(example):
    card = agent.LoveJoyCard(**example)
    agent.check_hook_length(card.hook, "love_joy")
    agent.check_expanded(card.expanded, "love_joy")
    # The client's own practises and closings may be shorter than the minimum set for new cards.
    assert agent.word_count(card.practise) <= config.practise_words("love_joy")[1]
    assert agent.word_count(card.closing) <= config.closing_words("love_joy")[1]


def _willingness_cards():
    text = (PROMPT_DIR / "willingness_reason.md").read_text(encoding="utf-8").split("# 9. Examples")[1]
    cards = []
    for chunk in text.split("\nPerson: ")[1:]:
        fields = dict(re.findall(r"^- (\w+): (.*(?:\n\n  .*)*)", chunk, re.MULTILINE))
        cards.append({"thought": chunk.split("\n")[0], **{n: v.replace("\n\n  ", "\n\n") for n, v in fields.items()}})
    return cards


def test_willingness_cards_are_found():
    assert len(_willingness_cards()) == 10


@pytest.mark.parametrize("example", _willingness_cards(), ids=lambda e: e["closing"][:30])
def test_willingness_examples_obey_ranges_without_slack(example):
    ranges = {
        "hook": (config.HOOK_MIN_WORDS, config.HOOK_MAX_WORDS),
        "expanded": (config.EXPANDED_MIN_WORDS, config.EXPANDED_MAX_WORDS),
        "practise": config.practise_words("willingness"),
        "closing": config.closing_words("willingness"),
    }
    for name, (low, high) in ranges.items():
        assert low <= agent.word_count(example[name]) <= high, (name, agent.word_count(example[name]))
    card = agent.Card(**{n: example[n] for n in agent.Card.model_fields})
    # The thinking names the teaching that the card uses, its shift and the willing part.
    assert re.search(r"Teaching: (\d+)", card.reflection)[1] == card.teaching.split()[0]
    assert 'Shift: From "' in card.reflection
    agent.check_plan(card.reflection)
    assert re.match(r"([1-9]|1\d|2[0-2]) [A-Z]", card.teaching)
    agent.check_expanded(card.expanded)
    agent.check_punctuation(card)
    agent.check_stock_word(f"{card.hook} {card.expanded} {card.closing}")
    agent.check_reassurance(f"{card.hook} {card.expanded} {card.closing}")
    agent.check_timeframe(card.practise, example["thought"])
    agent.check_unwritten(f"{card.hook} {card.expanded} {card.practise} {card.closing}", example["thought"])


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


@pytest.mark.parametrize("example", _willingness_cards(), ids=lambda e: e["closing"][:30])
def test_willingness_examples_keep_sentence_shape(example):
    hook, expanded = _sentences(example["hook"]), _sentences(example["expanded"])
    assert len(hook) == 2 and example["expanded"].count("\n\n") == 1
    assert max(hook + expanded + _sentences(example["practise"])) <= 20


@pytest.mark.parametrize("local_db, saves", [(True, 0), (False, 1)])
def test_local_db_controls_saving(monkeypatch, local_db, saves):
    card = agent.LoveJoyCard(**THINKING, hook="x", expanded="x", practise="x", closing="x")
    result = SimpleNamespace(output=card, usage=SimpleNamespace(input_tokens=1, output_tokens=1))
    calls = []
    monkeypatch.setattr(config, "PERSPECTIVES", {"love_joy": "Love & Joy"})
    monkeypatch.setattr(config, "SHOW_LOVE", True)
    monkeypatch.setattr(config, "LOCAL_DB", local_db)
    monkeypatch.setattr(config, "CORRECT_LOVE_JOY", False)
    monkeypatch.setattr(agent, "_run", lambda text, perspective: (text, result, None))
    monkeypatch.setattr(agent.db, "save_card", lambda *args: calls.append(args) or 7)
    assert agent.get_cards("I am tired") == [("love_joy", card, 7 if saves else None, False)]
    assert len(calls) == saves


NEW = {"hook": "new " * 26, "expanded": "new " * 40, "practise": "new " * 30, "closing": "Love stays."}


def _card_with_correction(monkeypatch, on=True, practise="Say one warm word.", error=None):
    """_run_card with both model calls faked. Returns its output and the number of corrections."""
    draft = agent.LoveJoyCard(**THINKING, hook="old", expanded="old", practise=practise, closing="old")
    usage = SimpleNamespace(input_tokens=10, output_tokens=5)
    calls = []

    def correct(text, card):
        calls.append(card)
        if error:
            raise error
        output = agent.CorrectedCard(missed="m", meaning="m", **NEW)
        return SimpleNamespace(output=output, usage=SimpleNamespace(input_tokens=100, output_tokens=50))

    monkeypatch.setattr(config, "CORRECT_LOVE_JOY", on)
    monkeypatch.setattr(agent, "_run", lambda text, perspective: (text, SimpleNamespace(output=draft, usage=usage), 0.01))
    monkeypatch.setattr(agent, "correct_love_joy", correct)
    monkeypatch.setattr(agent, "run_cost", lambda result: 0.02)
    return agent._run_card("I am tired", "love_joy"), len(calls)


def test_correction_replaces_the_card_and_adds_the_cost(monkeypatch):
    (_, card, tokens_in, tokens_out, cost), calls = _card_with_correction(monkeypatch)
    assert calls == 1 and card.model_dump() == NEW
    assert (tokens_in, tokens_out) == (110, 55) and cost == pytest.approx(0.03)


@pytest.mark.parametrize("change, calls_expected", [
    ({"on": False}, 0),
    ({"practise": "Are you thinking of harming yourself?"}, 0),
    ({"practise": "Your safety comes first."}, 0),
    ({"error": TimeoutError()}, 1),
])
def test_the_draft_is_shown_when_not_corrected(monkeypatch, change, calls_expected):
    (_, card, tokens_in, _, cost), calls = _card_with_correction(monkeypatch, **change)
    assert calls == calls_expected and card.hook == "old"
    assert (tokens_in, cost) == (10, 0.01)


def test_corrected_card_with_a_stub_practise_is_rejected():
    with pytest.raises(ModelRetry):
        agent.check_corrected(agent.CorrectedCard(missed="m", meaning="m", **{**NEW, "practise": "Play together."}))


def test_saved_card_has_the_version():
    card = dict.fromkeys(("hook", "expanded", "practise", "closing"), "x")
    row = agent.db.build_card_row("I am tired", card, "test", 1, 1, 0.0, "love_joy")
    assert row["version"] == config.CARD_VERSION == "v5"


def test_history_lists_only_this_version(monkeypatch):
    query = MagicMock()
    for step in ("table", "select", "eq", "order", "limit"):
        getattr(query, step).return_value = query
    monkeypatch.setattr(agent.db, "client", lambda: query)
    agent.db.list_cards()
    query.eq.assert_called_once_with("version", "v5")
