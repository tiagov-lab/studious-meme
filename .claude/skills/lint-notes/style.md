# Style rules for lint-notes

Two sources feed this file:

- Tiago's writing voice (`~/.claude/CLAUDE.md`, section "Writing voice").
- The Claudisms banlist (`~/space/wiki/raw/clippings/a living banlist of AI-writing tells.md`, from claudisms.ai, CC0). This file is a condensed copy. The team has no access to the wiki, so the copy lives here.

Both sources are in English. The notes are in Spanish. Each rule below has the Spanish form to search for. The Spanish forms are a first translation. Mark any doubtful match as a warning, not an error.

## Voice rules (V)

### V1 Simplified writing (ASD-STE100, in Spanish)

- One idea per sentence. A sentence has at most 20 words in a procedure and at most 25 words in a description.
- Use the active voice and the simple present tense.
- One word has one meaning. Do not swap synonyms for variety. Use the same term for the same concept in the whole RA.
- Use short, common words. Use the technical keyword from the course for technical things.
- Do not use two verbs where one verb works. A strong verb replaces a weak verb plus an adverb.
- Remove any word that does not change the meaning.

### V2 Lists

Use bullets for enumerations. Do not write three or more items as a comma list inside a sentence.

### V3 Banned words

Flag each match. The match is a warning inside a code block or a quoted exam statement. Skip those.

- Qualifiers: `quizá`, `quizás`, `tal vez`, `posiblemente`, `algo` (as an adverb), `bastante`, `casi`, `relativamente`, `posiblemente`, `podría decirse`.
- Permission-seekers: `creo que`, `me parece`, `parece que`, `vale la pena`, `cabe destacar`, `cabe señalar`, `es importante notar`.
- Filler: `simplemente`, `solo` (as a softener), `en realidad`, `básicamente`, `esencialmente`, `realmente`, `ciertamente`, `por supuesto`.
- Affirmation openers: `¡buena pregunta!`, `¡excelente!`, `claro que sí`.
- Dramatic connectors: `sin embargo`, `no obstante`, `importante:`, `crucialmente`, `notablemente`, `cabe resaltar`. Replace with a period and a new sentence, or `pero`.

### V4 Opening

- Lead with the point. Supporting detail follows only if needed.
- Do not restate the question or the title before the answer.
- Do not use the sandwich: announce, elaborate, summarize. Say it once.

### V5 Not in notes

The rule "finish every message with ` ~`" is for chat. Do not add it to notes.

## Claudisms (C)

Each entry is a pattern, the reason, and the plain replacement.

### C1 Formatting (language independent)

- Em dash (`—`): banned. Use a comma, a colon, parentheses, or a new sentence.
- Emoji: banned in all output.
- Horizontal rule (`---`) as a section divider in a note body: banned. Use headings. (YAML frontmatter and the `<details>` blocks are not affected.)
- More than one dashed aside in one sentence.
- Four or more short sentences in a row, with no change in length.

### C2 Structure

- Negative parallelism: `no solo X, sino también Y`, `no es X, es Y`, `esto no trata de X, sino de Y`, `Sin X. Sin Y. Solo Z.` Say the positive claim only.
- Announcing structure: `vamos a ver`, `veamos`, `a continuación`, `pasemos a`, `en esta sección`, `tres cosas`. Make the point.
- Throat-clearing: `el punto es`, `la clave es`, `al fin y al cabo`, `cuando se trata de`, `en esencia`, `en el fondo`, `aquí es donde entra`, `desglosémoslo`.
- Sweeping opener: `en el mundo actual`, `en la era digital`, `en un entorno cada vez más`.
- Closing one-liner that restates the thesis, and `en resumen`, `en conclusión`, `puntos clave` at the end of a topic.
- Vague stakes: `la pregunta llegará`, `se acerca el momento`. Name the exact question or event.

### C3 Value claims (tell the reader what to think)

- `vale la pena`, `merece la pena`, `digno de mención`, `cabe destacar`, `esto importa`, `lo importante es`, `lo interesante es`, `lo útil es`, `la forma correcta`, `la pregunta correcta`, `la herramienta adecuada`.
- Crowned superlatives and false singularity: `lo más importante`, `lo que más`, `el único`, `todo el juego`, `todo el punto`, `el factor clave`, `la mejor forma`. Give the reason, not the crown.
- Absolutes the reader can disprove: `nadie`, `todo el mundo`, `la mayoría de la gente`. Use one per page at most. Do not invent a population.
- `honestamente`, `sinceramente`, `la versión honesta`.

### C4 Metaphor verbs for plain relations

Replace with `es`, `ocurre`, `depende de`, `hace`, or state the fact.

- `vive en`, `reside en` (abstract place), `la forma de` (as in "shape of"), `el motor de`, `el corazón de`, `la física de`.
- `sostener`, `llevar`, `cargar` (a thought, an argument, a cost).
- `mueve`, `se mueve`, `apunta a`, `apuntar hacia`, `gira en torno a`, `descansa en`.
- `hace el trabajo`, `hace el trabajo pesado`, `se gana su lugar`.
- `nombra`, `poner nombre a` (for "say" or "spell out").
- `se compone`, `se acumula` (for a plain "adds up"), `compuesto` (growth metaphor).
- `sustrato`, `columna vertebral`, `pilar`, `eje`.
- `aterriza`, `impacta` (abstract), `golpea más fuerte`.
- `silenciosamente`, `discretamente` (a hidden-drama adverb).
- `asentado`, `sin resolver` (as a drama frame). Say `no hay acuerdo` or `falta decidir X`.

### C5 Corporate and hype vocabulary

Spanish forms of the English tics. Replace with the plain word.

- `profundizar`, `sumergirse en`, `desentrañar`, `desglosar` (from `delve`, `dive into`, `unpack`).
- `aprovechar` (as `leverage`), `potenciar`, `fomentar` (as `foster`), `impulsar`.
- `arrojar luz`, `allanar el camino`, `testimonio de`.
- `crucial`, `fundamental`, `pivotal`, `clave` as an adjective, `transformador`, `revolucionario`, `innovador`, `de vanguardia`.
- `robusto`, `fluido`, `integral`, `holístico`, `exhaustivo`, `intrincado`, `sin fisuras`.
- `panorama`, `ámbito`, `terreno` (figurative), `navegar` (figurative), `paradigma`.
- `lecciones aprendidas`, `hoja de ruta`, `norte`, `valor añadido`.

### C6 Pseudo-reflection

- `sigo volviendo a`, `la pregunta que me hago`, `donde aterricé`, `llegar a`, `me di cuenta`, `no lo planeé`, `lo que más me sorprendió`, `lo que me quedó`, `me impactó`.
- A first-person history that did not happen. Notes have no narrator. Use the impersonal form or the second person.

### C7 Spoken-word tells

Apply only to scripts or transcripts, not to notes.

## Exemptions

- The `**Término**: definición` format is required by `AGENTS.md`. The banlist flags "Bold term: explanation" lists as a tell. Keep the format. Do not flag it.
- Code blocks, Mermaid blocks, `<details>` answers that quote an exam statement, and inline code. Skip them.
- A technical term with the same spelling as a flagged word. Examples: `clave` in `clave primaria`, `clave foránea`, `clave de ordenación`; `integral` in `integridad`; `fluido` in a fluent-interface context; `eje` in an axis of a chart; `paradigma` in `paradigma orientado a objetos`; `solo` in `solo lectura`. Do not flag these.
- Headings given by `AGENTS.md`, such as `Idea clave`.

## Fixing

When fix mode is on:

- Rewrite only prose. Do not change code, identifiers, headings fixed by `AGENTS.md`, links, or the technical meaning.
- Keep each definition as one sentence in the `**Término**: definición` format.
- Use the plain replacement given for each entry. If no plain replacement keeps the meaning, delete the phrase and keep the fact.
- If a fix needs a fact that the note does not give, do not invent it. Add a `TODO:` line.
- Show the diff to the user before the commit.
