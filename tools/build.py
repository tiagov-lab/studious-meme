#!/usr/bin/env python3
"""Build one PDF per materia from the markdown notes.

Usage: tools/build.py [MODULE ...] [--md-only] [--no-todos]

TODO lines stay in the PDF. --no-todos removes them.

Pipeline: notes -> preprocess (this file) -> pandoc (typst writer) -> typst.
Output: dist/<MODULE>.pdf. Intermediate files: build/.
"""
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
DIST = ROOT / "dist"

MODULES = {
    "BD": "Bases de datos",
    "ED": "Entornos de desarrollo",
    "DASP": "Digitalización aplicada a los sectores productivos",
    "LMSGI": "Lenguajes de marcas y sistemas de gestión de información",
}

FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
MERMAID = re.compile(r"```mermaid[ \t]*\n(.*?)\n```", re.S)
DETAILS = re.compile(r"<details[^>]*>(.*?)</details>", re.S | re.I)
SUMMARY = re.compile(r"<summary>.*?</summary>", re.S | re.I)
TODO = re.compile(r"^\s*(?:-[ \t]+\[[ xX]\][ \t]+)?TODO(?:\(tiago\))?:.*\n?", re.M)


def num_key(name):
    m = re.match(r"(?:RA)?(\d+(?:\.\d+)*)", name)
    return tuple(int(n) for n in m.group(1).split(".")) if m else (999,)


def is_overview(path):
    return path.name.startswith("RA")


def shift_headings(text, by):
    out, in_fence = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
        m = None if in_fence else HEADING.match(line)
        if m:
            line = "#" * min(6, len(m.group(1)) + by) + " " + m.group(2)
        out.append(line)
    return "\n".join(out) + "\n"


def render_mermaid(text, use_mmdc):
    def sub(m):
        code = m.group(1)
        name = hashlib.sha1(code.encode()).hexdigest()[:12]
        src = BUILD / "diagrams" / f"{name}.mmd"
        svg = src.with_suffix(".svg")
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(code + "\n", encoding="utf-8")
        if use_mmdc and not svg.exists():
            cmd = [shutil.which("mmdc") or "mmdc", "-i", str(src), "-o", str(svg), "-q",
                   "-c", str(ROOT / "tools" / "mermaid.json")]
            subprocess.run(cmd, check=True)
        return f"![](diagrams/{name}.svg)"

    return MERMAID.sub(sub, text)


def extract_answers(text):
    """Remove <details> blocks. Return (text, [(label, body)])."""
    answers, label = [], "Respuestas"
    out, pos = [], 0
    for m in DETAILS.finditer(text):
        before = text[pos:m.start()]
        for line in before.splitlines():
            h = HEADING.match(line)
            if h and "autoevaluaci" not in h.group(2).lower():
                label = h.group(2).strip()
        body = SUMMARY.sub("", m.group(1)).strip()
        answers.append((label, body))
        out.append(before)
        out.append("_Respuestas: ver la clave al final del RA._")
        pos = m.end()
    out.append(text[pos:])
    return "".join(out), answers


def ra_files(entry):
    if entry.is_file():
        return [(entry, 0)]
    files = sorted(
        (p for p in entry.rglob("*.md")),
        key=lambda p: (-1,) if is_overview(p) else num_key(p.stem),
    )
    return [(p, 0 if is_overview(p) else len(p.relative_to(entry).parts))
            for p in files]


def build_module(mod, use_mmdc, keep_todos=True):
    parts = []
    for nf in sorted((ROOT / mod).iterdir(), key=lambda p: num_key(p.name.replace("NF", ""))):
        if not nf.is_dir():
            continue
        for ra in sorted(nf.iterdir(), key=lambda p: num_key(p.name)):
            ra_answers, ra_title = [], ra.stem
            for path, shift in ra_files(ra):
                text = path.read_text(encoding="utf-8")
                if not keep_todos:
                    text = TODO.sub("", text)
                text, answers = extract_answers(text)
                text = render_mermaid(text, use_mmdc)
                text = shift_headings(text, shift)
                parts.append(text)
                ra_answers += answers
                if is_overview(path) or ra.is_file():
                    m = HEADING.match(text.splitlines()[0]) if text.strip() else None
                    ra_title = m.group(2) if m else ra_title
            if ra_answers:
                key = [f"# Respuestas: {ra_title}\n"]
                for label, body in ra_answers:
                    key.append(f"## {label}\n\n{body}\n")
                parts.append("\n".join(key))
    BUILD.mkdir(exist_ok=True)
    md = BUILD / f"{mod}.md"
    md.write_text("\n\n".join(parts), encoding="utf-8")
    return md


def main(argv):
    md_only = "--md-only" in argv
    mods = [a for a in argv if not a.startswith("--")] or list(MODULES)
    for mod in mods:
        if mod not in MODULES:
            sys.exit(f"unknown module: {mod} (use {', '.join(MODULES)})")
    need = ["pandoc", "typst"] + ([] if md_only else ["mmdc"])
    missing = [t for t in need if not shutil.which(t)]
    if missing and not md_only:
        sys.exit("missing tools: " + ", ".join(missing))
    DIST.mkdir(exist_ok=True)
    for mod in mods:
        md = build_module(mod, use_mmdc=not md_only,
                          keep_todos="--no-todos" not in argv)
        print(f"{mod}: {md.relative_to(ROOT)}")
        if md_only:
            continue
        pdf = DIST / f"{mod}.pdf"
        subprocess.run([
            "pandoc", str(md), "-f", "gfm", "--pdf-engine=typst",
            "--toc", "--resource-path", str(BUILD),
            "-V", "lang=es", "-V", "papersize=a4",
            "-M", f"title={mod}: {MODULES[mod]}",
            "-o", str(pdf),
        ], check=True)
        print(f"{mod}: {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
