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
  set text(size: if entries.len() <= 44 { 11.5pt } else { 10.5pt })
  set par(spacing: 0.4em)
  let ordered = entries.sorted(key: key)
  columns(2, gutter: 1.5em, {
    for (i, (term, loc)) in ordered.enumerate() {
      if entries.len() <= 64 and i == calc.ceil(entries.len() / 2) { colbreak() }
      let page = counter(page).at(loc).first()
      if ordered.len() <= 44 and i > 0 and i != calc.ceil(ordered.len() / 2) and key(ordered.at(i - 1)).first() != key(ordered.at(i)).first() {
        v(0.95em)
      } else { v(0.35em) }
      block(width: 100%, breakable: false, link(loc.position(), [#term #box(width: 1fr, text(fill: luma(155), repeat[.])) #page]))
    }
  })
}
