#!/usr/bin/env python3
"""Build one PDF per materia from the markdown notes.

Usage: tools/build.py [MODULE ...] [--md-only] [--no-todos]

PDFs skip placeholder chapters. Other TODO lines stay in the PDF. --no-todos removes them.

Pipeline: notes -> preprocess (this file) -> pandoc (typst writer) -> typst.
Output: dist/<MODULE>.pdf. Intermediate files: build/.
"""
from datetime import date
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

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


def render_figures(text, path):
    """Keep local SVG links valid in the combined Markdown and PDF."""
    def copy(match):
        source = path.parent / match[1]
        name = hashlib.sha1(source.read_bytes()).hexdigest()[:12] + ".svg"
        target = BUILD / "diagrams" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        return f"![](diagrams/{name})"

    return re.sub(r"^!\[\]\(<?((?:\.\./\.\./NF[0-9]+ - [^/\n]+/)?(?:RA[0-9]+ - [^/\n]+/)?figuras/[\w-]+\.svg)>?\)$", copy, text, flags=re.M)


CAPTION = re.compile(
    r"^!\[\]\((diagrams/[\w.-]+\.svg)\)\n\n\*\*(Figura \d+\.)\*\* \*(.+)\*$", flags=re.M)


def typst_escape(text):
    return re.sub(r"([\\#$*_@<>\[\]`~])", r"\\\1", text)


def render_captions(text):
    """Muestra B: figure and caption stay together; caption is centered, 8 pt serif."""
    def block(m):
        return ("```{=typst}\n#align(center, block(breakable: false)[\n"
                f"#image(\"build/{m[1]}\")\n#v(2pt)\n"
                f"#text(size: 8pt)[*{m[2]}* {typst_escape(m[3])}]\n])\n```")
    return CAPTION.sub(block, text)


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


def ra_files(entry):
    if entry.is_file():
        return [(entry, 0)] if entry.suffix == ".md" else []
    files = sorted(
        (p for p in entry.rglob("*.md")),
        key=lambda p: (-1,) if is_overview(p) else num_key(p.stem),
    )
    def depth(path):
        if is_overview(path):
            return 0
        # A folder's own note (e.g. 4.4) heads its subtopics (4.4.1, ...).
        level = len(path.relative_to(entry).parts)
        if level > 1 and path.stem == path.parent.name:
            return level - 1
        return level

    return [(p, depth(p)) for p in files]


DEFINITION = re.compile(r'<a id="(def-[a-z0-9-]+)"></a>\*\*([^*]+)\*\*')
REFERENCE = re.compile(r'\[[^\]]+\]\(<?([^#>)]*)#(def-[^>)]+)>?\)')
REDUNDANT = {"idea clave", "explicación", "índice", "índice temático", "tabla de contenidos"}
DEFERRED = re.compile(r"^(prácticas?|ejercicios?|respuestas?|soluciones?|tarjetas de anki)\b")


class NoteIndex:
    """Check each source line and resolve references after reading the module."""

    def __init__(self):
        self.definitions = {}
        self.terms = {}
        self.references = []

    def scan(self, path, text):
        source = path.relative_to(ROOT).as_posix()
        seen = set()
        closing = None
        for number, line in enumerate(text.splitlines(), 1):
            where = f"{source}:{number}"
            if closing:
                if closing.fullmatch(line):
                    closing = None
                continue
            fence = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
            if fence:
                mark, language = fence.groups()
                if not language.strip():
                    raise ValueError(f"{where}: falta el lenguaje del bloque")
                closing = re.compile(r'\s*' + mark[0] + '{' + str(len(mark)) + r',}\s*')
                continue
            heading = HEADING.match(line.strip())
            if heading:
                title = heading[2].strip(' #*:').casefold()
                if DEFERRED.match(title):
                    raise ValueError(f"{where}: apartado aplazado «{heading[2]}»")
                if title in REDUNDANT:
                    raise ValueError(f"{where}: encabezado redundante «{heading[2]}»")
                if heading[1] == "##" and path.relative_to(ROOT).parts[0] in ("DASP", "LMSGI"):
                    seen.clear()

            prose = re.sub(r'(`+).*?\1', '', line)
            if re.search(r'<details\b', prose, re.I):
                raise ValueError(f"{where}: bloque de respuestas aplazado")
            if re.search(r'\]\(<?(?:[^()#]*/)?RA\d+[^#)]*\.md>?\)', prose, re.I):
                raise ValueError(f"{where}: enlaza la definición en lugar del resumen del RA")
            if '<a id="def-' in DEFINITION.sub('', prose):
                raise ValueError(f"{where}: ancla de definición sin término en negrita")
            for anchor, term in DEFINITION.findall(prose):
                key = " ".join(term.casefold().split())
                if anchor in self.definitions or key in self.terms:
                    first = self.terms.get(key, anchor)
                    origin = self.definitions[first]
                    raise ValueError(f"{where}: definición duplicada. Usa {origin['path']}"
                                     f":{origin['line']}#{first}")
                self.terms[key] = anchor
                self.definitions[anchor] = dict(term=term, path=source, line=number)
            for target, anchor in REFERENCE.findall(prose):
                if anchor in seen:
                    raise ValueError(f"{where}: enlace repetido a #{anchor}")
                seen.add(anchor)
                destination = path.parent / unquote(target) if target else path
                self.references.append((where, destination.resolve(), anchor))
        if closing:
            raise ValueError(f"{source}: bloque de código sin cerrar")

    def validate(self):
        for where, path, anchor in self.references:
            definition = self.definitions.get(anchor)
            if not definition or path != (ROOT / definition["path"]).resolve():
                raise ValueError(f"{where}: destino incorrecto para #{anchor}")


def has_notes(chapter):
    """Ignore headings and pending tasks when deciding whether to print an RA."""
    return any(line.strip() and not HEADING.match(line)
               for part in chapter for line in TODO.sub("", part).splitlines())


def pending_titles(chapter):
    """RA title and topic titles of a placeholder chapter, for the contents."""
    titles = [(len(m.group(1)), m.group(2).strip()) for part in chapter
              for m in map(HEADING.match, part.splitlines()) if m]
    ra = next((t for level, t in titles if level == 1), "")
    # A topic kept in a folder (4.4 with 4.4.1...) sits one level deeper.
    return ra, [t for level, t in titles
                if level == 2 or (level == 3 and re.match(r"\d+\.\d+\.? ", t))]


def module_entries(root):
    """The numbered 0.x notes introduce the shared case before the first NF."""
    groups = sorted((p for p in root.iterdir() if p.is_dir()),
                    key=lambda p: num_key(p.name.removeprefix("NF")))
    opening = sorted(root.glob("NF*/0.* - *.md"), key=lambda p: num_key(p.name))
    for path in opening:
        yield "Caso común", path
    for nf in groups:
        for entry in sorted(nf.iterdir(), key=lambda p: num_key(p.name)):
            if entry not in opening:
                yield nf.name, entry


def build_module(mod, use_mmdc, keep_todos=True):
    parts = []
    chapter_groups = []
    entries = []
    index = NoteIndex()
    for group, ra in module_entries(ROOT / mod):
        files = ra_files(ra)
        chapter = []
        for path, shift in files:
            text = path.read_text(encoding="utf-8")
            if "<!-- solo-referencia -->" in text:
                continue
            index.scan(path, text)
            if ra.is_file() and not text.lstrip().startswith("# "):
                text = f"# {ra.stem}\n\n{text}"
            if not keep_todos:
                text = TODO.sub("", text)
            text = render_figures(text, path)
            text = render_mermaid(text, use_mmdc)
            text = render_captions(text)
            text = shift_headings(text, shift)
            chapter.append(text)
        if chapter and (not use_mmdc or has_notes(chapter)):
            is_intro = chapter[0].splitlines()[0:1] == [f"# {group}"]
            chapter_groups.append((group, is_intro))
            entries.append((group, is_intro, None))
            parts.extend(chapter)
        elif chapter:
            entries.append((group, False, pending_titles(chapter)))
    index.validate()
    BUILD.mkdir(exist_ok=True)
    md = BUILD / f"{mod}.md"
    md.write_text("\n\n".join(parts), encoding="utf-8")
    data = json.dumps(index.definitions, ensure_ascii=False, indent=2, sort_keys=True)
    (BUILD / f"{mod}.definitions.json").write_text(data + "\n", encoding="utf-8")
    if use_mmdc:
        template = (ROOT / "tools/contents.typ").read_text(encoding="utf-8")
        table_style = ROOT / "tools" / f"{mod}.tables.typ"
        if table_style.exists():
            template += "\n" + table_style.read_text(encoding="utf-8")
        groups = ", ".join(
            f"({json.dumps(name, ensure_ascii=False)}, {json.dumps(intro)})"
            for name, intro in chapter_groups
        )
        listed = ", ".join(
            "(" + ", ".join([json.dumps(name, ensure_ascii=False), json.dumps(intro),
                             "none" if pending is None else
                             "(" + json.dumps(pending[0], ensure_ascii=False) + ", ("
                             + "".join(json.dumps(t, ensure_ascii=False) + ", " for t in pending[1])
                             + "))"]) + ")"
            for name, intro, pending in entries
        )
        template = template.replace("// contents entries", listed + ",")
        if not chapter_groups:
            template = "Este módulo aún no tiene apuntes."
        (BUILD / f"{mod}.contents.typ").write_text(
            template.replace("// chapter groups", groups + ","), encoding="utf-8")
    return md


def subject_index(mod, definitions):
    """Select PDF entries without changing the definition registry or links."""
    selection = ROOT / "tools" / f"{mod}.index.json"
    if selection.exists():
        labels = json.loads(selection.read_text(encoding="utf-8"))
    else:
        labels = {anchor: item["term"] for anchor, item in definitions.items()}
    entries = [
        f'({json.dumps(label, ensure_ascii=False)}, <{anchor}>),'
        for anchor, label in labels.items() if anchor in definitions
    ]
    if not entries:
        return ""
    template = (ROOT / "tools/subject-index.typ").read_text(encoding="utf-8")
    return template.replace("// definitions", "\n".join(entries))


def cover_metadata(mod):
    """Count module commits since its last release or completion."""
    major = minor = patch = 0
    base = changed = None
    for line in (ROOT / "VERSION").read_text(encoding="utf-8").splitlines():
        module, event, commit, stamp = line.split()
        if module not in MODULES or not re.fullmatch(r"[a-f0-9]{40}", commit):
            raise ValueError(f"Registro incorrecto en VERSION: {line}")
        if module != mod:
            continue
        if event == "release":
            minor += 1
        elif event == "complete" and not major:
            major, minor = 1, 0
        else:
            raise ValueError(f"Evento incorrecto en VERSION: {line}")
        base = commit
        changed = date.fromisoformat(stamp)

    def git(*args):
        try:
            return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()
        except subprocess.CalledProcessError as error:
            raise ValueError(f"No se puede comprobar el historial de {mod}") from error

    suffix = " (sin historial)"
    if ((ROOT / ".git").exists() and shutil.which("git")
            and git("rev-parse", "--is-shallow-repository") == "false"):
        if base and git("merge-base", base, "HEAD") != base:
            raise ValueError(f"El commit de VERSION no pertenece al historial de {mod}")
        paths = ["--", mod, f"tools/{mod}.*"]
        revision = f"{base}..HEAD" if base else "HEAD"
        patch = int(git("rev-list", "--count", revision, *paths))
        if patch:
            stamp = git("log", "-1", "--no-show-signature", "--no-notes", "--no-color",
                        "--format=%cs", revision, *paths)
            changed = date.fromisoformat(stamp)
        dirty = git("status", "--porcelain", "--untracked-files=normal", *paths)
        suffix = " (borrador)" if dirty else ""

    version = f"{major}.{minor}.{patch}{suffix}"
    if changed is None:
        return version, "Fecha desconocida"
    months = ("enero febrero marzo abril mayo junio julio agosto septiembre "
              "octubre noviembre diciembre").split()
    return version, f"{changed.day} de {months[changed.month - 1]} de {changed.year}"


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
        index = BUILD / f"{mod}.index.typ"
        definitions = json.loads((BUILD / f"{mod}.definitions.json").read_text(encoding="utf-8"))
        index.write_text(subject_index(mod, definitions), encoding="utf-8")
        title = BUILD / f"{mod}.title.typ"
        version, changed = cover_metadata(mod)
        title.write_text(
            "#page(numbering: none, margin: (top: 50mm, bottom: 15mm))[\n"
            "  #set par(justify: false)\n"
            "  #set text(hyphenate: false)\n"
            "  #align(center)[\n"
            f"    #text(size: 30pt, tracking: 4pt)[#upper[{MODULES[mod]}]]\n"
            "  ]\n"
            "  #place(top + center, dy: 199mm, text(size: 15pt)[Versión "
            f"{version}])\n"
            f"  #place(top + center, dy: 209mm, text(size: 15pt)[{changed}])\n"
            "]\n", encoding="utf-8")
        subprocess.run([
            "pandoc", str(md), "-f", "gfm+raw_attribute", "--pdf-engine=typst",
            "--lua-filter", str(ROOT / "tools" / "definitions.lua"),
            "--include-before-body", str(title),
            "--include-before-body", str(BUILD / f"{mod}.contents.typ"),
            "--include-after-body", str(index),
            "--resource-path", str(BUILD),
            "-V", "lang=es", "-V", "papersize=a4",
            "-M", f"pagetitle={MODULES[mod]}",
            "-o", str(pdf),
        ], check=True)
        print(f"{mod}: {pdf.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as error:
        sys.exit(str(error))
