#pagebreak(weak: true)
#heading(outlined: false)[Índice temático]
#context {
  let entries = ()
  for (term, target) in (
    // definitions
  ) {
    entries.push((upper(term.first()) + term.slice(term.first().len()), query(target).first().location()))
  }
  let key(entry) = lower(entry.first()).replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u").replace("ü","u").replace("ñ","n~")
  set text(size: if entries.len() <= 44 { 11.5pt } else if entries.len() <= 96 { 10.5pt } else { 9.4pt })
  set par(spacing: 0.4em)
  let gap = if entries.len() > 64 { 0.15em } else { 0.35em }
  let letter-gap = if entries.len() <= 44 { 0.95em } else if entries.len() <= 96 { 0.42em } else { 0.3em }
  // Hasta 48 entradas por columna. Los índices más largos fluyen entre páginas.
  let split = if entries.len() <= 128 { calc.ceil(entries.len() / 2) }
  let ordered = entries.sorted(key: key)
  columns(2, gutter: 1.5em, {
    for (i, (term, loc)) in ordered.enumerate() {
      let page = counter(page).at(loc).first()
      if i == split {
        colbreak()
      } else if i > 0 {
        let new-letter = key(ordered.at(i - 1)).first() != key(ordered.at(i)).first()
        v(if new-letter { letter-gap } else { gap })
      }
      block(width: 100%, breakable: false, link(loc.position(), [#term #box(width: 1fr, text(fill: luma(155), repeat[.])) #page]))
    }
  })
}
