#pagebreak(weak: true)
#heading(outlined: false)[Índice temático]
#context {
  let entries = ()
  let plain(c) = {
    if c.has("text") { c.text }
    else if c.has("children") { c.children.map(plain).join("") }
    else if c.has("body") { plain(c.body) }
    else { " " }
  }
  for h in query(heading) {
    if h.outlined {
      let title = plain(h.body)
      let prefix = title.match(regex("^(RA[0-9]+ +[-–] +|[0-9]+([.][0-9]+)+[.]? +)"))
      if prefix != none {
        let term = title.slice(prefix.end).trim(".", at: end)
        entries.push((term, h.location()))
      }
    }
  }
  for (term, target) in (
    // definitions
  ) {
    entries.push((upper(term.first()) + term.slice(term.first().len()), query(target).first().location()))
  }
  let key(entry) = lower(entry.first()).replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u").replace("ü","u").replace("ñ","n~")
  set text(size: 10.5pt)
  set par(spacing: 0.4em)
  columns(2, gutter: 1.5em, {
    for (i, (term, loc)) in entries.sorted(key: key).enumerate() {
      if entries.len() <= 64 and i == calc.ceil(entries.len() / 2) { colbreak() }
      let page = counter(page).at(loc).first()
      v(0.35em)
      block(width: 100%, breakable: false, link(loc.position(), [#term #box(width: 1fr, repeat[.]) #page]))
    }
  })
}
