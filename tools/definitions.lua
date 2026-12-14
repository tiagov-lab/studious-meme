-- Keep definition anchors when Pandoc combines the notes into a Typst PDF.
function RawInline(el)
  if el.format ~= "html" then return end
  local id = el.text:match('^<a id="(def%-[a-z0-9%-]+)">$')
  if id then
    return pandoc.RawInline("typst", "#box(width: 0pt)[]<" .. id .. ">")
  end
end

function Link(el)
  local anchor = el.target:match("^[^:]+%.md(#def%-[a-z0-9%-]+)$")
  if anchor then
    el.target = anchor
    return el
  end
end
