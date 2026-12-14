# AGENTS.md

This repo holds Tiago's study notes for the second-semester final exams of DAM (Spanish vocational degree). The notes are for revision. The exams are practical.

## Role of the agent

- Fix format only. Do not change the facts in a note.
- Flag a gap with a `TODO(tiago):` line in place. A gap is a missing rule or a missing example. Do not fill it.
- Do not delete content. Move doubtful text to a `TODO(tiago):` line.
- Tiago writes the content. The agent enforces the format.

## Layout

- Modules: `BD`, `ED`, `DASP`, `LMSGI`.
- Path: `<MODULE>/NF<n>/RA<n> - <name>/<n.m> - <topic>.md`.
- Each RA folder has one overview file `RA<n> - <name>.md`.
- `DASP` and `LMSGI` have one file per RA. No topic files.
- Never rename or move a file. The names are short for the Windows path limit. Keep new names short.

## Language

- Prose in Spanish.
- Technical keywords stay as the course writes them (`SELECT`, `GROUP BY`, `JOIN`).
- Tag every fenced code block with its language.

## Note format

Each topic note is a study guide. After reading it, the reader can pass a self-test on the topic.

- Short paragraphs are allowed. Use bullets for lists.
- Define each new term inline in bold at first use: `**Término**: definición en una frase.`
- If a note already defined the term, link to that note with a relative markdown link. Example: `[Consultas de resumen](../RA3 - Consultas de datos/3.3 - Consultas de resumen.md)`. Do not redefine it.
- Each time the note mentions code, add an example code block.
- Section order is free. Choose the order that teaches the topic best.
- End each note with a `## Autoevaluación` section:
  - 3 to 5 practical questions.
  - Hide the answers in a `<details>` block.

### RA overview file

- A topic index with relative links.
- A 2 to 3 line summary per topic.
- Do not copy detail from the topic notes.

### Single-file RAs (DASP, LMSGI)

- One `##` section per topic.
- Each section follows the topic note format, including its own `Autoevaluación`.

## Code dialects

- `BD`: MySQL/MariaDB by default.
- `BD` notes 4.4, 4.5 and all of RA5: T-SQL.
- `BD` RA7 (NoSQL): MongoDB.
- `ED`: Java (JUnit for tests). Git commands in `bash` blocks (4.3 and 4.4).
- `LMSGI`: XML, XSD, XSLT, XPath, JSON. Also HTML, CSS, JavaScript where the RA needs them.

## Diagrams

- `ED` UML diagrams (clases, secuencia, casos de uso, actividad, estados) use Mermaid code blocks.
- Each diagram has a one-line caption.
- The PDF build renders each Mermaid block to SVG with `mmdc`.

## PDF build

The end result is one PDF per materia (`BD`, `ED`, `DASP`, `LMSGI`). A script builds them from the notes. Do not edit generated files.

- Docs for requirements, install steps, usage and build steps: `README.md`, section "Generar los PDFs".
- Script: `tools/build.py [MODULE ...]`. Pipeline: preprocess in `tools/build.py`, then `pandoc` (typst writer and typst engine). `--md-only` writes only `build/<MODULE>.md`.
- Output goes to `dist/<MODULE>.pdf`. `dist/` is gitignored.
- Style: plain academic. Default typst look, serif body, no color.
- Order in each PDF: module, NF, RA, topic, by number.
- Mermaid blocks: `mmdc` renders each block to SVG in `build/diagrams/`. Typst embeds the SVG.
- Self-test answers: `tools/build.py` moves each `<details>` block into an answer key. The key sits at the end of its RA. Questions stay at the end of their note.
- `TODO(tiago):` lines: `tools/build.py` removes them from the PDF.
- Write notes in plain markdown. Use only features that pandoc converts: headings, bullets, tables, fenced code, links, bold, `<details>`.
- Required tools: `typst`, `pandoc`, `mmdc`. On thinky all three sit in `~/.local/bin`. `tools/mermaid.json` turns off HTML labels so typst renders the SVG text.

## Git

- Small commits. One commit per note.
- Message format: `<MODULE> <RA.topic>: <change>`. Example: `BD 3.3: add GROUP BY example`.
