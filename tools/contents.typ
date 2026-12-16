#heading(outlined: false)[Tabla de contenidos]
#let groups = (
  // chapter groups
)
#context {
  let chapter = 0
  let previous = none
  set par(spacing: 0.26em)
  for h in query(heading) {
    if not h.outlined or h.level > 2 { continue }
    let loc = h.location()
    let is-ra = h.level == 1
    if is-ra {
      let (group, intro) = groups.at(chapter)
      chapter += 1
      if group != previous {
        block(above: 0.85em, sticky: true, link(loc.position(), strong(group)))
        previous = group
        if intro { continue }
      }
    }
    let number = counter(page).at(loc).first()
    block(inset: (left: if is-ra { 1em } else { 2.2em }), spacing: 6.5pt,
      width: 100%, breakable: false, sticky: is-ra,
      link(loc.position(), [#h.body #box(width: 1fr, repeat[.]) #number])
    )
  }
  assert.eq(chapter, groups.len())
}
#pagebreak(weak: true)
#set page(margin: (x: 25mm, y: 24mm))
#set text(size: 11.5pt)
#set par(leading: 0.62em, spacing: 1.05em)
#show heading.where(level: 2): set text(size: 13pt)
#let chapter-number = counter("published-chapter")
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  if it.outlined {
    context {
      let i = chapter-number.get().first()
      let (group, intro) = groups.at(i)
      let first = i == 0 or group != groups.at(i - 1).first()
      if first and not intro and group.starts-with("NF") {
        block(sticky: true, below: 10pt,
          text(size: 20pt, weight: "bold", group.replace(" - ", " · ", count: 1)))
      }
    }
    chapter-number.step()
  }
  it
}
#set raw(theme: none)

// Muestra I. Mantener el código en línea con el formato de la prosa.
#let sql-token = regex("--.*|'(?:''|[^'])*'|\"[^\"]*\"|`[^`]*`|[A-Za-z_][A-Za-z_0-9]*")
#let sql-keywords = (
  "ADD ALTER AND AS AUTO_INCREMENT BY CASCADE CAST CHAR CHECK COLUMN CONSTRAINT "
  + "COALESCE COUNT CREATE DATABASE DATE DATETIME DECIMAL DEFAULT DELETE DESCRIBE DIV DROP "
  + "ENGINE ENUM EXPLAIN FOR FOREIGN FROM GRANT GRANTS GROUP HAVING IDENTIFIED "
  + "IN INDEX INNER INSERT INT INTO IS JOIN KEY LEFT LIMIT MOD MODIFY NOT NULL ON "
  + "OPTION OR ORDER PRIMARY REFERENCES RESTRICT REVOKE RIGHT SELECT SET SHOW "
  + "TABLE TABLES TO UNIQUE UNSIGNED UPDATE USE USER VALUES VARCHAR VIEW WHERE WITH"
).split(" ")
#show raw.where(block: true): code => {
  let lines = code.text.split("\n")
  let has-output = code.lang in ("sql-with-output", "javascript-with-output")
  set text(font: ("Noto Sans Mono", "DejaVu Sans Mono"), size: 9.4pt, ligatures: false, hyphenate: false)
  set smartquote(enabled: false)
  set par(justify: false)
  block(
    width: 100%, spacing: 8pt, breakable: lines.len() > 40, sticky: has-output,
    inset: (x: 9pt, y: 8pt), fill: rgb("#f9f9f9"), stroke: 0.5pt + luma(130),
    grid(
      columns: (14pt, 1fr), column-gutter: 10pt, row-gutter: 4.7pt,
      ..lines.enumerate(start: 1).map(((n, line)) => (
        align(right, text(size: 8pt, fill: luma(105), str(n))),
        {
          if code.lang in ("sql", "sql-with-output") {
            show sql-token: token => if token.text in sql-keywords {
              strong(token)
            } else { token }
            text(line)
          } else { text(line) }
        },
      )).flatten()
    )
  )
}
