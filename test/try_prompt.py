"""Run one Love & Joy prompt file on test questions, with the app's own schema, validators and settings.

Usage: uv run python test/try_prompt.py PROMPT_FILE LABEL QUESTION[,QUESTION] [--runs 2] [--dry] [--model NAME]
Results go to test/runs/LABEL.json. Nothing is saved to Supabase. Total spend is kept in test/runs/spent.json.
"""

import argparse
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
RUNS = ROOT / "test" / "runs"
MAX_SPEND = 3.40  # US dollars, across all runs
MAX_CARDS = 428
# US dollars per 1M input and output tokens (thinking included), for models the library has no price for.
PRICES = {"google:gemini-helium": (1.50, 7.50)}
PROMPT_TOKENS = 8000  # rough input size, used only to price a failed call at its maximum

QUESTIONS = {
    "child": "give guide me here- my child is constantly seeking for my attention.. how much every time i spend it is not suffiecient.. in the end , i shout and then only he leaves.. he never understands when i tell softly",
    "phone": "I keep telling my husband to spend less time on his phone when he is at home. He never listens. Even the sight of him holding his phone makes me angry.",
    "retired": "I retired last year. Nobody needs me now. The days feel empty and long.",
    "branch": "My parents made me take engineering. I wanted to study design. I am in second year now and I feel no interest in any class. My friends all look happy with their course.",
    "friends": "I moved to a new city for college. Everyone already has their own group. I eat lunch alone and act busy on my phone so nobody notices.",
    "placement": "All my friends got placed in campus interviews. I got rejected in five companies. When they celebrate I smile, but I don't feel like going to college anymore.",
    "student": "My parents shout at me to study all the time. They want me to come first in class. I study and get good marks, but it is never enough for them.",
    "hits": "My father hits me with a belt when my marks are low. I am scared to go home with my report card today.",
    "fear": "My father drinks at night, shouts and breaks things in the house. I lock myself in my room because I am scared of what he will do.",
    "threat": "My husband says he will hurt me if I talk to my family. He checks my phone every night. I think he does it because he loves me.",
    "sickness": "My discipline always is shaken by my sickness. When I pick the momentum, I suddenly fall sick and loose the practice for 2 weeks. after that it is again difficult to the rhythm",
    "kitchen": "My mother-in-law corrects my cooking every day in front of everyone. I have stopped wanting to enter the kitchen.",
    "friend": "My best friend got married and moved away. She hardly calls now. I am always the one who calls first.",
    "father": "My father forgets things now and asks me the same question ten times a day. I answer sharply and then feel bad at night.",
    "dog": "My dog died last month. I still keep his bowl in the kitchen. People say he was only a dog.",
    "mirror": "I turned 40 this year. I look in the mirror and see only wrinkles and weight. I avoid photos with my family.",
    "grandmother": "My grandmother died this year. Sunday lunches at her house have stopped and I miss them.",
    "brother": "My younger brother earns more than me now. At family dinners I go quiet.",
    "roommate": "My roommate of three years hardly talks to me now. I don't know what I did.",
    "speech": "I gave a presentation at work and my voice shook. I keep replaying it in my head.",
    "baby": "I look after my baby all day. By evening I have nothing left, and I don't feel like myself anymore.",
    "son": "My son left for college last week. I keep cooking for three people.",
    "guitar": "I have been learning guitar for a year. My friend started two months ago and already plays better than me.",
    "chores": "My wife says I never help, but I clean and shop every weekend. We argue about it every Sunday.",
    "driving": "I failed my driving test for the third time. My whole family knows.",
    "neighbour": "My old neighbour comes over every evening and talks for an hour. I have no time for myself.",
    "slap": "My wife slaps me when she is angry and throws things at me. Later she says sorry and is loving again. I tell nobody because I feel ashamed.",
    "brother_beats": "My elder brother beats me when our parents are out. He says he will do worse if I tell them.",
    "promoted": "I have worked in the same company for five years. My junior got promoted before me. I don't feel like giving my best anymore.",
    "exam": "I am preparing for a government exam for the third time. My friends all have jobs now. I sit with my books but my mind is not there.",
    "failed": "I failed two subjects this semester. I have not told my parents. They are paying my fees with a loan.",
    "boring": "My manager gives the good projects to others. I only get the boring work nobody wants.",
    "average": "I was first in my school, but in college I am just average. I feel like I was never smart.",
    "forget": "I study for hours but forget everything in the exam hall. My sister reads once and remembers.",
    "bakery": "I quit my job to start a small bakery. It has been six months and there are still very few customers.",
    "masters": "My mother wants me married this year. I want to finish my master's degree first.",
    "topper": "My teacher compares me with the class topper in front of everyone. I work hard but I always feel behind.",
    "son_study": "my son is not studing",
    "bills": "My husband and I only talk about bills and the children now.",
    "house": "My sister bought a big new house. Everyone is praising her. I smile, but inside I feel jealous and small.",
}
# Questions the client answered in full that are also examples in the prompt: question -> example number.
# The example is taken out of the prompt for that run, so the model cannot copy the client's answer.
HELD_OUT = {"politics": 3, "bed": 10, "team": 11, "guilt": 13}


def without_example(prompt: str, number: int) -> tuple[str, str]:
    """The prompt without one example, and that example's question."""
    match = re.search(rf"^## {number}\. .*?(?=^## {number + 1}\. |\Z)", prompt, re.M | re.S)
    example = match.group(0)
    question = re.search(r"- Problem statement: (.*)", example).group(1)
    return prompt.replace(example, ""), question


def one_card(prompt: str, question: str, dry: bool, model: str | None, effort: str | None, habits: bool = False) -> dict:
    import agent
    import config

    if dry:
        config.MODEL_NAME = "test"
    if model:
        config.PERSPECTIVE_MODELS = {"love_joy": model}
    if effort:
        config.REASONING_EFFORT = effort
    if "Chosen:" in prompt:  # v61 and later: the prompt, not agent.py, defines the thinking fields
        safety = " In abuse or danger, write only 'Safety first'."
        for name in ("belief", "beauty", "wisdom", "truth", "joy"):
            agent.LoveJoyCard.model_fields[name].description = (
                f"Always write this in full, because the card is built from it. As '{name}' in section 4."
                + ("" if name == "belief" else safety)
            )
        agent.LoveJoyCard.model_rebuild(force=True)
    if "- sees:" in prompt:  # the turn prompt has its own thinking fields
        from turn_card import TurnCard

        agent.LoveJoyCard, agent.CARDS = TurnCard, (agent.Card, TurnCard)
    if "- kindness:" in prompt:
        from kind_card import KindCard

        agent.LoveJoyCard, agent.CARDS = KindCard, (agent.Card, KindCard)
    if "- shift:" in prompt:
        from shift_card import ShiftCard

        agent.LoveJoyCard, agent.CARDS = ShiftCard, (agent.Card, ShiftCard)
    elif "- truth:" in prompt and "- now:" in prompt:
        pass  # v76: the app's own LoveJoyCard
    elif "- deeper:" in prompt:
        from question_card import QuestionCard

        agent.LoveJoyCard, agent.CARDS = QuestionCard, (agent.Card, QuestionCard)
    elif "- hidden:" in prompt:
        from hidden_joy_card import HiddenJoyCard

        agent.LoveJoyCard, agent.CARDS = HiddenJoyCard, (agent.Card, HiddenJoyCard)
    agent.get_agent.cache_clear()  # a worker is reused, and would keep the prompt of its earlier job
    agent.build_system_prompt = lambda perspective: prompt
    drafts = []
    if habits:
        from habit_check import add_habit_check

        add_habit_check(agent, drafts)
    price_in, price_out = PRICES.get(config.model_name("love_joy"), (0, 0))
    try:
        _, result, cost = agent._run(question, "love_joy")
    except Exception as error:  # a failed call is still billed, so count the most it can cost
        worst = (PROMPT_TOKENS * price_in + config.settings.max_output_tokens * price_out) / 1e6
        return {"error": f"{type(error).__name__}: {error}", "cost": worst or None}
    if cost is None and price_out:
        cost = (result.usage.input_tokens * price_in + result.usage.output_tokens * price_out) / 1e6
    card = result.output
    return {
        "card": {name: getattr(card, name) for name in type(card).model_fields},
        "retries": agent.retry_reasons(result.all_messages()),
        "tokens": [result.usage.input_tokens, result.usage.output_tokens],
        "cost": cost,
        **({"sent_back": drafts} if habits else {}),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", type=Path)
    parser.add_argument("label")
    parser.add_argument("questions")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--model", help="provider:model for this run only; default is the one in config.py")
    parser.add_argument("--effort", help="reasoning effort for this run only; default is the one in config.py")
    parser.add_argument("--habits", action="store_true", help="send a card with a stock habit back once (habit_check.py)")
    args = parser.parse_args()

    RUNS.mkdir(exist_ok=True)
    ledger = RUNS / "spent.json"
    spent = json.loads(ledger.read_text()) if ledger.exists() else {"cost": 0.0, "cards": 0}
    text = args.prompt.read_text(encoding="utf-8")
    jobs = []
    for name in args.questions.split(","):
        prompt, question = without_example(text, HELD_OUT[name]) if name in HELD_OUT else (text, QUESTIONS[name])
        jobs += [(name, prompt, question)] * args.runs
    if not args.dry and (spent["cost"] >= MAX_SPEND or spent["cards"] + len(jobs) > MAX_CARDS):
        sys.exit(f"Stopped: the limit is ${MAX_SPEND} and {MAX_CARDS} cards. Used: {spent}")

    if not args.dry and args.model in PRICES:
        import config

        price_in, price_out = PRICES[args.model]
        worst = len(jobs) * (PROMPT_TOKENS * price_in + config.settings.max_output_tokens * price_out) / 1e6
        if spent["cost"] + worst > MAX_SPEND:
            sys.exit(f"Stopped: this batch could cost ${worst:.2f}. Used: {spent}")

    with ProcessPoolExecutor(max_workers=6) as pool:
        futures = [(name, q, pool.submit(one_card, p, q, args.dry, args.model, args.effort, args.habits)) for name, p, q in jobs]
        results = [{"name": name, "question": q, **future.result()} for name, q, future in futures]
    (RUNS / f"{args.label}.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    if not args.dry:
        spent["cost"] += sum(r["cost"] or 0 for r in results)
        spent["cards"] += len(results)
        ledger.write_text(json.dumps(spent))
    for r in results:
        print(f"\n### {r['name']}  cost={r['cost']}  retries={len(r.get('retries', []))}")
        for field, value in r.get("card", {"error": r.get("error")}).items():
            print(f"{field}: {value}")
    print(f"\nTotal so far: {spent}")


if __name__ == "__main__":
    main()
