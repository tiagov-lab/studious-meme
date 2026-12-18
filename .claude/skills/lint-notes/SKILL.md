---
name: lint-notes
description: Lint study notes against the AGENTS.md note format and the writing-voice and Claudisms rules, and optionally rewrite the prose to fix style findings. Use when the user asks to lint, check, review, validate, clean or fix a note, an RA folder or a module, or before a commit that changes a note.
---

# lint-notes

Check notes against `AGENTS.md`, sections "Formato de los apuntes" and "Estructura", and against the style rules in `style.md` (same folder). Read `AGENTS.md` and `style.md` first. If `AGENTS.md` disagrees with this file or `style.md`, `AGENTS.md` wins.

## Modes

- **Check** (default): report findings. Do not edit notes.
- **Fix** (the user passes `--fix` or asks to fix, clean or rewrite): apply the style fixes (V and C checks) to prose only. Follow the "Fixing" section of `style.md`. Structure findings (T, S, R, A) stay as a report, because they change content. Show the diff before any commit. Make one commit per note, in the format of `AGENTS.md`.

## Scope

- With a path argument, check that file or folder.
- With no argument, check files changed in `git status` and `git diff --name-only HEAD`.
- Skip `build/`, `dist/` and `tools/`.
- A stub note has only a `TODO:` line. Report it as `stub` and run no other check on it.

## Checks

Each check has an ID. Report the ID, the file and line, and a one-line fix.

### Topic note (`<n.m> - <tema>.md`, BD and ED)

- **T1** The file has an `## Idea clave` heading.
- **T2** The only `##` headings are `Idea clave`, `Ejemplo` and `Práctica`, in that order. `Ejemplo` and `Práctica` are optional.
- **T3** `Idea clave` has at least one definition in the form `**Término**: definición.` The definition is one sentence.
- **T4** The note has no more than 150 lines. Between 150 and 180 is a warning. Above 180 is an error.
- **T5** `Práctica` has exactly 2 exercises.
- **T6** Each exercise has one `<details>` block with a `<summary>` and the answer.
- **T7** A topic with code has a code block in `Ejemplo`.
- **T8** A theory-only topic has no code blocks. Its `Ejemplo` is a table or a Mermaid block. Its `Práctica` questions have short answers.
- **T9** The note has no appendix heading (`Apéndice`, `Referencia rápida`).

### Single-file RA (DASP and LMSGI)

- **S1** Each topic is a `##` heading.
- **S2** Under each topic, the structure headings are `###`. Apply T1 to T3 and T5 to T9 per topic.
- **S3** The topic has no more than 150 lines.

### RA summary file (`RA<n> - <nombre>.md`)

- **R1** It does not list or describe its topics. The PDF table of contents does that.
- **R2** It has no characters or story. A case shared by several RA lives in a `0.x` note of the NF, like `BD/NF2 - SQL y bases de datos relacionales/0.1 - Tienda.md`.
- **R3** If only this RA uses its data, it presents the data (a schema, an XML document or a table).
- **R4** It has no copied detail from the topic notes.

### All notes

- **A1** The text is in Spanish. Technical keywords (`SELECT`, `GROUP BY`, `JOIN`) stay as in the course.
- **A2** Each fenced code block has a language.
- **A3** Each term is defined once. A term defined in another note is a relative link, not a second definition. Search the RA with `grep -rn '\*\*Término\*\*:'` for duplicates.
- **A4** Examples and exercises use the RA dataset. They do not redefine it.
- **A5** The dialect matches the module:
  - `BD`: MySQL/MariaDB. T-SQL in 4.4, 4.5 and all of RA5. MongoDB in RA7.
  - `ED`: Java and JUnit. Git commands in `bash` blocks in 4.3 and 4.4.
  - `LMSGI`: XML, XSD, XSLT, XPath, JSON. HTML, CSS and JavaScript where the RA needs them.
- **A6** Each figure has a one-line caption. In `ED`, figures are draw.io files in `figuras/`, not Mermaid blocks. A caption explains each shape the figure uses.
- **A7** The Markdown uses only elements Pandoc converts: headings, bullets, tables, fenced code, links, bold, `<details>`.
- **A8** Doubtful text and unverified answers keep a `TODO:` line.
- **A10** The text does not mention the course, its capsules, its material or its assignments (`el curso`, `la cápsula`, `el material`, `la práctica`). It has no `Ampliación` label.
- **A11** No characters who act in a story. In BD tables and LMSGI XML, a personal name may appear as a data value. In ED and DASP, no personal names: use the role (`el cliente`, `el usuario`) and a code such as `P1`.
- **A12** Headings name the concept or operation, never the case.
- **A13** A worked algorithm appears in one topic only. Another topic links to it or uses a simpler example.
- **A9** The path follows `<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md`. Report a path over 200 characters.

### Style (all notes, rules in `style.md`)

- **V1** The prose follows simplified writing: short sentences, one idea each, active voice, one term per concept.
- **V2** Enumerations of three or more items use bullets, not a comma list.
- **V3** The text has no banned qualifier, permission-seeker, filler, affirmation opener or dramatic connector.
- **V4** Each section leads with the point. It does not restate the title, announce itself, or end with a summary.
- **C1** The text has no em dash, emoji, `---` divider, stacked dashed asides, or run of four short sentences.
- **C2** The text has no negative parallelism, structure announcement, throat-clearing, sweeping opener or closing one-liner.
- **C3** The text has no value claim, crowned superlative, invented absolute or honesty qualifier.
- **C4** The text has no metaphor verb for a plain relation.
- **C5** The text has no corporate or hype word.
- **C6** The text has no pseudo-reflection and no invented first-person history.

Severity: C1 and V3 matches outside code are errors. All other V and C matches are warnings. Apply the exemptions in `style.md` before you report.

## Mechanical pre-checks

Run these from the repo root before the judgment checks.

```bash
# T4/S3: line counts over 150
find BD ED DASP LMSGI -name '*.md' -exec awk 'END{ if (NR>150) print FILENAME": "NR" lines" }' {} \;

# A2: fences with no language (opening fences only)
awk 'FNR==1{open=0} /^```/{ if(!open){ if($0=="```") print FILENAME":"FNR; open=1 } else open=0 }' $(find BD ED DASP LMSGI -name '*.md')

# T2/T9: unexpected level-2 headings in BD and ED topic notes
grep -rn '^## ' BD ED --include='[0-9]*.md' | grep -v -e '## Idea clave' -e '## Ejemplo' -e '## Práctica'

# A9: long paths
find BD ED DASP LMSGI -name '*.md' | awk 'length($0)>200'

# A10: references to the course and extension labels
grep -rniE 'el curso|del curso|la cápsula|el material|la práctica|ampliación' BD ED DASP LMSGI --include='*.md'

# A11/A12: personal names (list the capitalised words that are not at a sentence start, then read them)
grep -rnoP '(?<![.!?] )(?<!^)(?<!# )\b[A-ZÁÉÍÓÚ][a-záéíóúñ]{2,}\b' ED --include='*.md' | cut -d: -f3 | sort | uniq -c | sort -rn | head -40

# A13: the same algorithm in several topics
grep -rlniE 'búsqueda binaria' BD ED --include='*.md'

# C1: em dashes, emoji, horizontal rules in note bodies
grep -rnP '—|[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]' BD ED DASP LMSGI --include='*.md'
grep -rn '^---$' BD ED DASP LMSGI --include='*.md'

# V3: banned words (case-insensitive, whole words)
grep -rniwE 'quizás?|tal vez|posiblemente|bastante|simplemente|básicamente|esencialmente|realmente|ciertamente|sin embargo|no obstante|crucialmente|notablemente|vale la pena|cabe destacar|cabe señalar|creo que|parece que' BD ED DASP LMSGI --include='*.md'

# C2/C5: common structure and hype phrases
grep -rniE 'no solo .* sino|en resumen|en conclusión|veamos|vamos a ver|a continuación|en esencia|al fin y al cabo|cuando se trata de|profundiz|aprovech|robust|holístic|panorama|paradigma' BD ED DASP LMSGI --include='*.md'
```

A grep match is a candidate, not a finding. Read the line, apply the exemptions in `style.md`, then report. A text search does not catch a new phrase with the same shape. Read each note once by eye for C2 to C6.

## Output

- Start with a count: files checked, errors, warnings.
- List findings grouped by file. Use the format `ID file:line - fix`.
- End with the files that pass all checks.
- Do not claim that answers run. The team reviews answers by eye.
- In fix mode, list each rewrite as `ID file:line - old -> new`, then show the diff.
