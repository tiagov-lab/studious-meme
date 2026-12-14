---
name: lint-notes
description: Check study notes against the note format in AGENTS.md. Use when the user asks to lint, check, review or validate a note, an RA folder or a module, or before a commit that changes a note.
---

# lint-notes

Check notes against `AGENTS.md`, sections "Formato de los apuntes" and "Estructura". Read `AGENTS.md` first. If it disagrees with this file, `AGENTS.md` wins. Report findings. Do not edit notes unless the user asks.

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

- **R1** It has an index of topics with relative links. Each link target exists.
- **R2** Each topic has a 2 to 3 line summary.
- **R3** It defines the RA dataset (a schema or an XML document) in a code block. Report a missing dataset as a warning when the RA has any `Ejemplo`.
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
- **A6** In `ED`, each Mermaid diagram has a one-line caption.
- **A7** The Markdown uses only elements Pandoc converts: headings, bullets, tables, fenced code, links, bold, `<details>`.
- **A8** Doubtful text and unverified answers keep a `TODO:` line.
- **A9** The path follows `<MÓDULO>/NF<n> - <tema del NF>/RA<n> - <nombre>/<n.m> - <tema>.md`. Report a path over 200 characters.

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
```

## Output

- Start with a count: files checked, errors, warnings.
- List findings grouped by file. Use the format `ID file:line - fix`.
- End with the files that pass all checks.
- Do not claim that answers run. The team reviews answers by eye.
