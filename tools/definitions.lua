-- Keep definition anchors when Pandoc combines the notes into a Typst PDF.
function RawInline(el)
  if el.format ~= "html" then return end
  local id = el.text:match('^<a id="(def%-[a-z0-9%-]+)">$')
  if id then
    return pandoc.RawInline("typst", "#box(width: 0pt)[]<" .. id .. ">")
  end
end

function Link(el)
  local anchor = el.target:match("^[^:]+%.md(#[a-z0-9%-]+)$")
  if anchor then
    el.target = anchor
    return el
  end
end

-- Mantén cada consulta junto a la salida que le sigue en el PDF.
function Blocks(blocks)
  for i = 2, #blocks do
    local code, output = blocks[i - 1], blocks[i]
    local lang = code.t == "CodeBlock" and code.classes[1]
    if (lang == "sql" or lang == "javascript")
        and output.t == "CodeBlock" and output.classes[1] == "output" then
      code.classes[1] = lang .. "-with-output"
      blocks[i - 1] = code
    end
  end
  return blocks
end
