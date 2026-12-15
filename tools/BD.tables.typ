// Tablas Markdown de BD. Las figuras de draw.io conservan su propio formato.
#show table: t => {
  let head = t.children.first()
  if type(t.align) != array or head.func() != table.header { return t }
  let n = t.columns.len()
  let cells = t.children.filter(c => c.func() == table.cell)
  let last = cells.len() / n
  let labels = head.children.map(c => c.body)
  let summary = labels == ([Expresión], [Qué calcula], [Resultado])
  let arithmetic = labels == ([Operación], [Expresión en MySQL], [Resultado])
  set text(size: if n >= 5 { 10pt } else { 10.5pt })
  table(
    columns: if summary { (178pt, 1fr, 75pt) } else if arithmetic { (1fr, 1.4fr, 0.8fr) } else { t.columns },
    inset: (x: 6pt, y: 4pt),
    align: (x,y) => if y == 0 { center } else {
      let a = t.align.at(x)
      if a == auto { left } else { a }
    },
    fill: (_,y) => if y == 0 { luma(238) },
    stroke: (x,y) => (
      bottom: if y == 0 or y == last { 0.5pt + luma(145) } else { 0.25pt + luma(208) },
      right: if y == 0 and x < n - 1 { 0.4pt + luma(190) },
    ),
    table.header(..labels.map(label => strong(label))),
    ..cells,
  )
}

// La salida de SQL conserva las columnas y acompaña a la consulta.
#show raw.where(block: true, lang: "output"): result => {
  set text(font: ("Noto Sans Mono", "DejaVu Sans Mono"), size: 9.4pt, ligatures: false)
  set par(leading: 3pt)
  block(width: 100%, breakable: false, above: 3pt, below: 8pt,
    inset: (left: 33pt, y: 4pt), stroke: (left: 1pt + luma(165)),
    text(result.text))
}
