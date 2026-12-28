"""Correct the saved drafts again with the current correct.md, after free checks.

Usage: uv run python test/redo.py OUT RUN[,RUN]   (runs whose rows hold "draft" and "card")
Writes OUT.json (new cards), OUT_now.json (the runs' cards) and OUT_draft.json, ready for blind.py.
"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor

import correct as c
from pydantic_ai import ModelRetry

MODEL, WORST = "openai:gpt-6.1-terra", 0.013


def free_checks() -> None:
    source = (c.HERE.parent / "prompt/love_joy.md").read_text(encoding="utf-8")
    flat = lambda t: re.sub(r"\W+", " ", t.replace("*", "")).lower()
    from blind import client_card  # noqa: PLC0415
    good = dict(missed="m", meaning="m", hook="w " * 26, expanded="w " * 40, practise="w " * 30, closing="Love stays.")
    c.app.check_corrected(c.app.CorrectedCard(**good))
    for bad in ({"hook": "w"}, {"practise": "Play together."}, {"expanded": "w"}):
        try:
            c.app.check_corrected(c.app.CorrectedCard(**good | bad))
        except ModelRetry:
            continue
        raise SystemExit(f"accepted a bad card: {bad}")
    safe = c.correct("q", {k: "x" for k in ("hook", "expanded", "closing")} | {"practise": "Your safety comes first."}, "p", None)
    assert safe["route"] == "draft kept for safety"
    assert not re.search(r"\bchild|unlimited|minutes of your time|being wanted", c.CORRECT, re.I), "child wording"
    for name in ("politics", "team", "guilt"):
        client, shown = client_card(name), c.load(name)[2]
        assert all(flat(v) in flat(source) for v in client.values()), f"{name}: client words differ"
        assert all(flat(v) in flat(c.CORRECT) for v in client.values()), f"{name}: client words differ in the prompt"
        assert not any(flat(v) in flat(shown) for v in client.values()), f"{name}: sees its own answer"
    print("free checks passed")


def main() -> None:
    out, runs = sys.argv[1], sys.argv[2].split(",")
    rows = [r for run in runs for r in json.loads((c.RUNS / f"{run}.json").read_text())]
    ledger = c.RUNS / "spent.json"
    spent = json.loads(ledger.read_text())
    assert spent["cost"] + WORST * len(rows) <= c.MAX_SPEND and spent["cards"] + len(rows) <= c.MAX_CARDS, spent

    def one(r):
        prompt = c.load(r["name"])[2] if r["name"] in c.QUESTIONS else c.CORRECT
        try:
            return {"name": r["name"], "question": r["question"]} | c.correct(r["question"], r["draft"], prompt, MODEL)
        except Exception as error:
            return {"name": r["name"], "question": r["question"], "error": repr(error), "cost": 0.02}

    with ThreadPoolExecutor(5) as pool:
        new = list(pool.map(one, rows))
    spent = {"cost": spent["cost"] + sum(r["cost"] for r in new), "cards": spent["cards"] + len(new)}
    ledger.write_text(json.dumps(spent))
    save = lambda label, data: (c.RUNS / f"{label}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
    save(out, new)
    base = lambda key: [{"name": r["name"], "question": r["question"], "card": r[key]} for r in rows]
    save(f"{out}_now", base("card"))
    save(f"{out}_draft", base("draft"))
    for r in new:
        print("\n##", r["name"], r.get("route"), r.get("error", ""), round(r["cost"], 4))
        for k, v in (r.get("card") or {}).items():
            print(f"{k}: {v}")
    print(spent)


if __name__ == "__main__":
    if "check" in sys.argv:
        free_checks()
    else:
        main()
