"""Shuffle cards from several runs into one unlabelled file per question. Usage: python test/blind.py OUT_DIR RUN[,RUN]"""
import json, random, re, sys
from pathlib import Path

RUNS = Path(__file__).parent / "runs"
CLIENT_CHILD = {
    "hook": "There is something beautiful about being wanted by your child. But you can cherish that love without being available every moment or exhausting yourself in giving.",
    "expanded": "Your child may be seeking the joy of being with you, not simply more minutes of your time. Create moments of togetherness that both of you look forward to. Let your child discover that your love remains even when your attention is elsewhere.",
    "practise": "Today, spend ten minutes playing something you both enjoy wholeheartedly. Before beginning, tell your child when you will finish and reconnect. End with affection and calmly honour that boundary, even if your child protests. Make togetherness something joyful rather than demanding.",
    "closing": "Love can be unconditional without attention being unlimited.",
}
CLIENT_STUDENT = {
    "hook": "Your parents may be looking at how far you are from coming first, but don't forget to celebrate how far you have already come in your own journey.",
    "expanded": "There is so much joy in understanding something new, discovering your abilities and watching yourself grow. Do not let the pressure of securing a rank take that joy away. Your parents' expectations may come from concern for your future, but you deserve encouragement, not constant shouting.",
    "practise": "After studying today, appreciate one new thing you learned and one effort you are proud of. During a calm moment, tell your parents how much their appreciation would encourage you. If expressing this feels difficult, speak to a trusted adult.",
    "closing": "Discover the joy of learning, beyond the rank.",
}
# A third argument, "no-practise", hides the practise from the graders.
FIELDS = ("hook", "expanded", "closing") if "no-practise" in sys.argv else ("hook", "expanded", "practise", "closing")
# Questions the client answered that are also examples: name -> example number, and the client's section to hide from the grader.
ANSWERED = {"politics": (3, 4), "team": (11, 12), "guilt": (13, 13), "bed": (10, 11)}
EXAMPLES = (Path(__file__).parent / "love_joy_v60.md").read_text(encoding="utf-8")
STANDARD = (Path(__file__).parents[1] / "docs/feedback/love-joy-feedback.md").read_text(encoding="utf-8")


def section(text: str, number: int) -> str:
    return re.search(rf"^## {number}\. .*?(?=^## \d+\. |^# |\Z)", text, re.M | re.S).group(0)


def client_card(name: str) -> dict | None:
    if name == "child":
        return CLIENT_CHILD
    if name == "student":
        return CLIENT_STUDENT
    if name not in ANSWERED:
        return None
    example = section(EXAMPLES, ANSWERED[name][0])
    return {f: re.search(rf"^- {f}: (.*)", example, re.M).group(1) for f in CLIENT_CHILD}


def main() -> None:
    out, labels = Path(sys.argv[1]), sys.argv[2].split(",")
    out.mkdir(parents=True, exist_ok=True)
    cards = {}
    for label in labels:
        for number, r in enumerate(json.loads((RUNS / f"{label}.json").read_text()), 1):
            if r.get("card"):
                cards.setdefault((r["name"], r["question"]), []).append((f"{label}#{number}", r["card"]))
    key = {}
    for (name, question), items in cards.items():
        if client_card(name):
            items.append(("CLIENT", client_card(name)))
        # The grader learns the client's taste from every answer except the ones to this question and to the test question.
        hidden = STANDARD.replace(section(STANDARD, 14), "")
        if name in ANSWERED:
            hidden = hidden.replace(section(hidden, ANSWERED[name][1]), "")
        (out / f"standard_{name}.md").write_text(hidden, encoding="utf-8")
        random.Random(f"{name}{labels}").shuffle(items)
        text = [f"# The person's message\n\n{question}"]
        for letter, (label, card) in zip("ABCDEFGHIJKLMNOP", items):
            key[f"{name}-{letter}"] = label
            text.append(f"## Card {letter}\n\n" + "\n\n".join(f"{f}: {card[f]}" for f in FIELDS))
        (out / f"{name}.md").write_text("\n\n".join(text), encoding="utf-8")
    (RUNS / f"key_{'_'.join(labels)}.json").write_text(json.dumps(key, indent=1))


if __name__ == "__main__":
    main()
