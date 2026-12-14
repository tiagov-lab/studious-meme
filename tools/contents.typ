#outline(title: [Tabla de contenidos], depth: 2)
#pagebreak(weak: true)
#set page(margin: (x: 25mm, y: 24mm))
#set text(size: 11.5pt)
#set par(leading: 0.62em, spacing: 1.05em)
#show heading.where(level: 2): set text(size: 13pt)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  it
}
#set raw(theme: none)
