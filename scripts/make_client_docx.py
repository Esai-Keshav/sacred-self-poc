"""Build the client Word doc from live prompts.

    uv run --with python-docx python scripts/make_client_docx.py [version]

No version: current config version, output named after current git branch.
With version (e.g. v3): doc built as if that language version were active,
app config untouched, output named after the version.
Prompts stay verbatim; only heading/list/bold markup becomes Word styling.
"""

import difflib
import os
import re
import subprocess
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from docx import Document
from docx.dml.color import RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX

import prompts as prompts_mod
from prompts import build_system_prompt

_ARGS = sys.argv[1:]
VERSION = next((a for a in _ARGS if a not in ("love", "wr", "w", "diff", "raw", "legend", "noex") and not a.startswith("base:")), None)
NOEX = "noex" in _ARGS  # drop the Examples section from built prompts
DIFF_BASE = next((a.split(":", 1)[1] for a in _ARGS if a.startswith("base:")), "HEAD")
ONLY_LOVE = "love" in _ARGS
WILLINGNESS_REASON = "wr" in _ARGS
ONLY_WILLINGNESS = "w" in _ARGS
DIFF = "diff" in _ARGS  # render changes vs git HEAD: green=new, red=removed, yellow=edited
RAW = "raw" in _ARGS  # prompt text only: today line + system prompt, no title/intro
LEGEND = "legend" in _ARGS  # colour key on top, for edits made later (no diff applied)
if VERSION:
    prompts_mod.LANGUAGE_FILES.setdefault(VERSION, f"language_{VERSION}.md")
    prompts_mod.config.PROMPT_VERSION = VERSION

OUT_DIR = Path(__file__).parent.parent / "docs"
HEADING_LEVELS = {"#": 2, "##": 2, "###": 3, "####": 4}
BOLD, ITALIC, CODE = re.compile(r"\*\*(.+?)\*\*"), re.compile(r"\*(.+?)\*"), re.compile(r"`([^`]+?)`")
LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")


TAG_STYLE = {"new": WD_COLOR_INDEX.BRIGHT_GREEN, "edited": WD_COLOR_INDEX.YELLOW}


def rich(par, text, tag=None):
    text = LINK.sub(r"\1", text)
    parts = re.split(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)", text)
    for part in parts:
        if not part:
            continue
        run = par.add_run()
        if BOLD.fullmatch(part):
            run.text, run.bold = part[2:-2], True
        elif CODE.fullmatch(part):
            run.text, run.font.name = part[1:-1], "Consolas"
        elif ITALIC.fullmatch(part):
            run.text, run.italic = part[1:-1], True
        else:
            run.text = part
        if tag in TAG_STYLE:
            run.font.highlight_color = TAG_STYLE[tag]
        elif tag == "removed":
            run.font.strike = True
            run.font.color.rgb = RGBColor(0xFF, 0x00, 0x00)


def add_prompt(doc, prompt):
    """prompt: plain text, or tagged lines [(line, tag)] from diff_lines()."""
    lines = prompt if isinstance(prompt, list) else [(l, None) for l in prompt.splitlines()]
    in_code = False
    for raw, tag in lines:
        line = raw.strip()
        if line.startswith("```"):
            in_code = not in_code
            continue
        if not line or set(line) <= {"-", "_", "*"}:
            continue
        heading = re.match(r"^(#{1,4})\s+(.*)", line)
        if heading and not in_code:
            par = doc.add_heading(level=HEADING_LEVELS[heading.group(1)])
            rich(par, heading.group(2).replace("**", ""), tag)
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(set(c) <= {"-", " "} for c in cells):
                continue
            rich(doc.add_paragraph(), " — ".join(cells), tag)
            continue
        if line.startswith(("- ", "* ")):
            rich(doc.add_paragraph(style="List Bullet"), line[2:], tag)
        elif re.match(r"^\d+\.\s", line):
            rich(doc.add_paragraph(style="List Number"), re.sub(r"^\d+\.\s", "", line), tag)
        elif line.startswith("> "):
            par = doc.add_paragraph()
            rich(par, line[2:], tag)
            for r in par.runs:
                r.italic = True
        else:
            rich(doc.add_paragraph(), line, tag)


_OLD_CACHE = {}


def old_prompt(perspective):
    """Prompt as built from git HEAD files, or None if HEAD cannot be built."""
    if perspective in _OLD_CACHE:
        return _OLD_CACHE[perspective]
    repo = Path(__file__).parent.parent
    result = None
    with tempfile.TemporaryDirectory(dir="/tmp/opencode") as tmp:
        arc = subprocess.run(f"git archive {DIFF_BASE} prompt prompts.py config.py | tar -x -C {tmp}",
                             shell=True, cwd=repo, capture_output=True, text=True)
        if arc.returncode == 0:
            code = (
                "import sys; sys.path.insert(0, '.')\n"
                "import prompts, config\n"
                f"prompts.LANGUAGE_FILES.setdefault({VERSION!r}, 'language_' + {VERSION!r} + '.md') if {VERSION!r} else None\n"
                f"config.PROMPT_VERSION = {VERSION!r} if {VERSION!r} else config.PROMPT_VERSION\n"
                "sys.stdout.write(prompts.build_system_prompt(sys.argv[1]))\n"
            )
            run = subprocess.run([sys.executable, "-c", code, perspective], cwd=tmp,
                                 env={**os.environ, "PYTHONPATH": tmp}, capture_output=True, text=True)
            if run.returncode == 0:
                result = run.stdout
            else:
                print(f"diff baseline failed for {perspective}: {run.stderr.strip()[-300:]}")
    _OLD_CACHE[perspective] = result
    return result


def diff_lines(old, new):
    """Tag lines: new=green, removed=red, edited=yellow (old text stays red)."""
    a, b = old.splitlines(), new.splitlines()
    tagged = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "equal":
            tagged += [(l, None) for l in b[j1:j2]]
        elif op == "insert":
            tagged += [(l, "new") for l in b[j1:j2]]
        elif op == "delete":
            tagged += [(l, "removed") for l in a[i1:i2]]
        else:  # replace
            tagged += [(l, "removed") for l in a[i1:i2]]
            tagged += [(l, "edited") for l in b[j1:j2]]
    return tagged


def add_p(doc, perspective):
    new = build_system_prompt(perspective)
    if NOEX:
        new = new.split("\n\n## Examples")[0]
    if DIFF:
        old = old_prompt(perspective)
        add_prompt(doc, diff_lines(old, new) if old else new)
    else:
        add_prompt(doc, new)


def build():
    if ONLY_LOVE:
        suffix = f"{VERSION or 'love'}-love-and-joy" if VERSION else "love-and-joy"
    elif WILLINGNESS_REASON:
        suffix = f"{VERSION or 'wr'}-willingness-reason" if VERSION else "willingness-reason"
    elif ONLY_WILLINGNESS:
        suffix = f"{VERSION or 'w'}-willingness" if VERSION else "willingness"
    elif VERSION:
        suffix = VERSION
    else:
        suffix = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True).stdout.strip() or "branch"
    if DIFF:
        suffix += "-diff"
    if RAW:
        doc = Document()
        doc.core_properties.title = "Willingness prompt"
        doc.core_properties.subject = "Exact system prompt passed to the model"
        if LEGEND:
            doc.add_heading("Legend", level=1)
            for text, tag in (
                ("Green highlight: newly added line.", "new"),
                ("Red strikethrough: removed line.", "removed"),
                ("Yellow highlight: edited line.", "edited"),
            ):
                rich(doc.add_paragraph(style="List Bullet"), text, tag)
            doc.add_paragraph("Use these colours when you edit this prompt.")
        doc.add_paragraph(prompts_mod.today_line(datetime.now(prompts_mod.config.DISPLAY_TZ)))
        add_p(doc, "willingness")
        out = OUT_DIR / f"Sacred-Self-AI-Prompts-{VERSION or 'raw'}-willingness-prompt-only{'-legend' if LEGEND else ''}.docx"
        doc.save(out)
        print(f"wrote {out} ({out.stat().st_size:,} bytes)")
        return out
    doc = Document()
    doc.core_properties.title = "Sacred Self — AI Prompts"
    doc.core_properties.subject = f"Prompts version {VERSION or prompts_mod.config.PROMPT_VERSION}"

    title = doc.add_heading("Sacred Self — AI Prompts", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(f"For review. Prepared {date.today().strftime('%d %B %Y')}.").alignment = WD_ALIGN_PARAGRAPH.CENTER

    if DIFF:
        doc.add_heading("How to read the colours", level=1)
        for text, tag in (
            ("Green highlight: newly added line.", "new"),
            ("Red strikethrough: removed line.", "removed"),
            ("Yellow highlight: edited line. New text yellow, old text red.", "edited"),
        ):
            rich(doc.add_paragraph(style="List Bullet"), text, tag)
        doc.add_paragraph(f"Changes are measured against: {DIFF_BASE}.")

    doc.add_heading("What the AI receives each time", level=1)
    for bullet in (
        "The person's own message, exactly as written.",
        "Today's date, so words like \"today\" and \"this week\" make sense.",
        "Nothing else about the person. No name, no account details, no past messages or cards.",
    ):
        doc.add_paragraph(bullet, style="List Bullet")

    if ONLY_LOVE:
        doc.add_heading("The Love & Joy card", level=1)
        doc.add_paragraph(
            "The Love & Joy card helps the person discover a more expansive way of experiencing the same situation. "
            "It recognises overlooked goodness, dissolves separation, reveals the possibilities of unconditional love "
            "and discovers what can genuinely be appreciated, nurtured or celebrated, even before the problem is resolved."
        )
        doc.add_paragraph("Its full instructions follow, exactly as given to the AI.")
        doc.add_heading("Prompt — Love & Joy", level=1)
        add_p(doc, "love_joy")
    elif ONLY_WILLINGNESS:
        doc.add_heading("The Willingness card", level=1)
        doc.add_paragraph(
            "The Willingness card helps the person take part in their own growth: see what is theirs to own, "
            "learn from the moment, and take one clear step."
        )
        doc.add_paragraph(
            "Its full instructions follow, exactly as given to the AI. "
            "Worked examples sit at the end of the prompt, under Examples."
        )
        doc.add_heading("Prompt — Willingness", level=1)
        add_p(doc, "willingness")
    elif WILLINGNESS_REASON:
        doc.add_heading("The two cards", level=1)
        doc.add_paragraph(
            "Every message can produce these two cards. The Willingness card helps the person take part in their own "
            "growth: see what is theirs to own, learn from the moment, and take one clear step. The Reason card helps "
            "the person see the situation clearly: separate what happened from what it means, and understand what to do next."
        )
        doc.add_paragraph("Each card follows its own full instructions, printed below exactly as given to the AI.")
        doc.add_heading("Prompt 1 — Willingness", level=1)
        add_p(doc, "willingness")
        doc.add_heading("Prompt 2 — Reason", level=1)
        add_p(doc, "reason")
    else:
        doc.add_heading("The two cards", level=1)
        doc.add_paragraph(
            "Every message produces two cards. The Willingness card helps the person take part in their own "
            "growth: see what is theirs to own, learn from the moment, and take one clear step. The Love & Joy "
            "card looks at the same moment from kindness and appreciation: what is good in the people involved, "
            "and one warm, natural thing to do or say."
        )
        doc.add_paragraph("Each card follows its own full instructions, printed below exactly as given to the AI.")
        doc.add_heading("Prompt 1 — Willingness", level=1)
        add_p(doc, "willingness")
        doc.add_heading("Prompt 2 — Love & Joy", level=1)
        add_p(doc, "love_joy")

    out = OUT_DIR / f"Sacred-Self-AI-Prompts-{suffix}.docx"
    doc.save(out)
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")
    return out


if __name__ == "__main__":
    build()
