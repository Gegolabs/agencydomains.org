-- Adapta el cuerpo de los libros a la caja de 6×9 (solo la edición impresa).
--   · tablas: anchos de columna según su contenido; las muy anchas, apaisadas
--   · código: sin resaltado (en papel, el estilo monocromo subraya las claves); el cuerpo de letra baja hasta que quepa la línea más larga
--   · código en línea largo: puntos de corte tras / . _ - : { }
--   · .destacado y .cajateaser: entornos LaTeX (este último, en teaser.lua)
-- Metadatos: caja-pt (ancho de caja) y caja-apaisada-pt (alto de caja), en puntos.
local CAJA, ALTO = 315, 540
local utf8len = function(s) return utf8.len(s) or #s end
-- ancho de un texto en caracteres medios: mayúsculas y flechas ocupan más
local function ancho_txt(s)
  local n = 0
  for _, c in utf8.codes(s) do
    if (c >= 0x2190 and c <= 0x27FF) then n = n + 2.4
    elseif c == 0x2014 then n = n + 2
    elseif (c >= 65 and c <= 90) or (c >= 0xC0 and c <= 0xDE) then n = n + 1.42
    else n = n + 1 end
  end
  return n
end
local raw = function(s) return pandoc.RawBlock('latex', s) end

local function celda(c)
  local t = pandoc.utils.stringify(c.contents)
  local larga = 0
  for w in t:gmatch('%S+') do
    -- una palabra larga puede partirse por guion o barra
    for p in (w .. '-'):gmatch('([^%-/]*)[%-/]') do larga = math.max(larga, ancho_txt(p)) end
  end
  return ancho_txt(t), larga
end

local function filas(t)
  local r = {}
  for _, f in ipairs(t.head.rows) do r[#r + 1] = f end
  for _, b in ipairs(t.bodies) do for _, f in ipairs(b.body) do r[#r + 1] = f end end
  return r
end

-- La salida de pandoc (longtable) como tabular, que no se parte entre páginas.
local function a_tabular(t)
  local x = pandoc.write(pandoc.Pandoc({ t }), 'latex')
  local function quita(pat, rep) local k; x, k = x:gsub(pat, rep)
    if k == 0 then error('imprenta.lua: tabla inesperada, no hallé ' .. pat) end end
  quita('\\begin{longtable}%[%]', '\\begin{tabular}')
  quita('\\endhead%s*\\bottomrule\\noalign{}%s*\\endlastfoot', '')
  quita('\\end{longtable}', '\\bottomrule\\end{tabular}')
  return x
end

-- Una tabla que se parte no deja sola la primera fila ni las dos últimas:
-- \\\\* prohíbe el corte tras esas filas.
local function a_longtable(t)
  local x = pandoc.write(pandoc.Pandoc({ t }), 'latex')
  local a, b = x:match('^(.*\\endlastfoot\n)(.*)$')
  if not a then error('imprenta.lua: longtable inesperada') end
  local _, n = b:gsub('\\\\\n', '')
  local k = 0
  b = b:gsub('\\\\\n', function()
    k = k + 1
    return (k == 1 or k == n - 1 or k == n - 2) and '\\\\*\n' or '\\\\\n' end)
  return a .. b
end

-- Devuelve los bloques que reemplazan a la tabla y su alto estimado en puntos.
local napaisadas = 0
local function tabla(t)
  local n = #t.colspecs
  local total, palabra, maxi = {}, {}, {}
  local R = filas(t)
  for i = 1, n do total[i], palabra[i], maxi[i] = 0, 0, 0 end
  for _, f in ipairs(R) do
    for i, c in ipairs(f.cells) do
      if i <= n then
        local l, w = celda(c)
        total[i] = total[i] + l; palabra[i] = math.max(palabra[i], w); maxi[i] = math.max(maxi[i], l)
      end
    end
  end
  local suma, textual = 0, 0
  for i = 1, n do suma = suma + maxi[i]; if maxi[i] > 14 then textual = textual + 1 end end
  local apaisada = n >= 6 and textual >= 5
  local cuerpo = (n >= 8 or apaisada) and 8 or 9
  local ancho = (apaisada and ALTO or CAJA) - 8 * n
  local car = cuerpo * 0.5             -- ancho medio de un carácter, con margen para negritas
  local w, usado = {}, 0
  if suma * car <= ancho then          -- cabe entera: columnas a su medida
    for i = 1, n do w[i] = (maxi[i] * car + 3) end
  else
    local peso, tp = {}, 0
    for i = 1, n do
      w[i] = math.min(palabra[i], 13) * car * 1.08 + 3
      if maxi[i] <= 12 then w[i] = math.max(w[i], maxi[i] * car + 3) end
      usado = usado + w[i]
      peso[i] = math.sqrt(math.max(maxi[i] * car - w[i], 0) * math.max(total[i] / #R * car, 1)); tp = tp + peso[i]
    end
    local resto = ancho - usado
    if resto > 0 and tp > 0 then
      for i = 1, n do w[i] = w[i] + resto * peso[i] / tp end
    end
  end
  usado = 0
  for i = 1, n do usado = usado + w[i] end
  local f = usado > ancho and ancho / usado or 1
  for i = 1, n do t.colspecs[i] = { t.colspecs[i][1], w[i] * f / ancho } end
  -- \hspace{0pt} deja silabear también la primera palabra de la celda
  t = t:walk { Plain = function(p)
    table.insert(p.content, 1, pandoc.RawInline('latex', '\\hspace{0pt}')); return p end }
  local size = cuerpo == 8 and '\\scriptsize' or '\\footnotesize'
  if apaisada then
    local x = a_tabular(t)   -- flotante girado de una página
    napaisadas = napaisadas + 1
    local et = 'impr-apaisada-' .. napaisadas
    return { raw('\\noindent{\\small\\itshape (La tabla va apaisada en la página~\\pageref{' .. et .. '}.)\\par}'),
      raw('\\begin{sidewaystable}[p]\\centering\\scriptsize\\phantomsection\\label{' .. et .. '}\n' .. x .. '\n\\end{sidewaystable}') }, 20
  end
  local alto, inicio, linea = 16, 16, cuerpo == 8 and 9.6 or 11.2
  for _, fila in ipairs(R) do
    local k = 1
    for i, c in ipairs(fila.cells) do
      if i <= n then k = math.max(k, math.ceil(ancho_txt(pandoc.utils.stringify(c.contents)) * car * 1.12 / (w[i] * f))) end
    end
    alto = alto + k * linea + 4
    if fila == R[1] or fila == R[2] or fila == R[3] then inicio = alto end
  end
  -- Hasta 60 % de la caja: entera. Más alta: longtable, que arranca con sitio
  -- para la cabecera y dos filas.
  if alto < ALTO * 0.6 then
    return { raw('\\begin{savenotes}\\par\\addvspace{6pt}\\noindent\\hfil{' .. size .. '\n' .. a_tabular(t) ..
      '}\\par\\addvspace{10pt}\\end{savenotes}') }, alto + 16
  end
  return { raw('{\\renewcommand{\\imprTabla}{' .. size .. '}\n' .. a_longtable(t) .. '\n}') }, inicio + 30
end

function CodeBlock(b)
  local m = 1
  for l in (b.text .. '\n'):gmatch('(.-)\n') do m = math.max(m, utf8len(l)) end
  -- Source Code Pro al 85 %: 0,6 em × 0,85 por carácter
  local s = math.min(9, (CAJA - 2) / (m * 0.6 * 0.85))
  s = math.max(s, 6.5)
  local fv = string.format('\\begingroup\\fvset{fontsize=\\fontsize{%.2f}{%.2f}\\selectfont}', s, s * 1.3)
  return { raw(fv .. '\n\\begin{Verbatim}\n' .. b.text .. '\n\\end{Verbatim}\n\\endgroup') }
end

function Code(c)
  if utf8len(c.text) < 12 then return nil end
  local out = pandoc.List()
  for p in c.text:gmatch('[^/%._%-:{}]*[/%._%-:{}]*') do
    if p ~= '' then
      if #out > 0 then out:insert(pandoc.RawInline('latex', '\\allowbreak{}')) end
      out:insert(pandoc.Code(p))
    end
  end
  return out
end

function Div(d)
  if d.classes:includes('destacado') then
    local r = pandoc.List({ raw('\\begin{destacado}') }); r:extend(d.content); r:insert(raw('\\end{destacado}'))
    return r
  end
end

-- Str con barras («agencia/persona»): permitir el corte tras la barra
function Str(e)
  if utf8len(e.text) < 12 or not e.text:find('/') or e.text:find('://') then return nil end
  local out = pandoc.List()
  for p in e.text:gmatch('[^/]*/?') do
    if p ~= '' then
      if #out > 0 then out:insert(pandoc.RawInline('latex', '\\allowbreak{}')) end
      out:insert(pandoc.Str(p))
    end
  end
  return out
end

-- Sin puntos de corte dentro de los títulos. Las letras del glosario (A, B, C…)
-- no entran al índice: serían 23 líneas de una letra.
function Header(h)
  if h.level == 2 and utf8len(pandoc.utils.stringify(h)) == 1 then
    h.classes:insert('unnumbered'); h.classes:insert('unlisted')
  end
  return h, false
end

-- Reserva de espacio: ningún título queda solo al pie, y una tabla no se
-- separa de su título ni del párrafo que la presenta. El alto lo
-- estima tabla().
function Blocks(bs)
  -- los comentarios HTML (<!-- FIG:… -->) no se imprimen, pero separarían un título de lo suyo
  bs = bs:filter(function(b) return not (b.t == 'RawBlock' and b.format:match('html')) end)
  local out = pandoc.List()
  local pend = pandoc.List()      -- títulos (y párrafo corto) a la espera de lo que sigue
  local altop = 0
  local function vuelca(alto)
    if #pend > 0 or alto > 0 then
      if altop + alto > 0 then out:insert(raw(string.format('\\imprReserva{%.0fpt}', altop + alto))) end
      out:extend(pend); pend = pandoc.List(); altop = 0
    end
  end
  for k, b in ipairs(bs) do
    local sig = bs[k + 1]
    if b.t == 'Header' and b.level == 1 then vuelca(0); out:insert(b)
    elseif b.t == 'Header' then
      if #pend > 0 and pend[#pend].t ~= 'Header' then vuelca(0) end
      pend:insert(b); altop = altop + 34
      if not sig then vuelca(0) end
    elseif b.t == 'Figure' and #pend > 0 and sig then
      pend:insert(b)                         -- flota: el título se queda con el texto que sigue
    elseif b.t == 'Table' then
      local r, alto = tabla(b)
      -- la figura que acaba de flotar puede quedarse con el sitio, aquí o en la página siguiente
      if bs[k - 1] and bs[k - 1].t == 'Figure' then
        if #pend > 0 then vuelca(alto) end
        out:insert(raw(string.format('\\imprReservaTrasFigura{%.0fpt}', alto)))
      else vuelca(alto) end
      out:extend(r)
    elseif b.t == 'Para' and sig and sig.t == 'Table' then
      local l = math.ceil(ancho_txt(pandoc.utils.stringify(b)) * 5.3 / CAJA)
      if l > 7 then vuelca(#pend > 0 and 45 or 0); out:insert(b)
      else pend:insert(b); altop = altop + l * 13.6 + 6 end
    elseif b.t == 'Para' and sig and sig.t ~= 'Header' and
           utf8len(pandoc.utils.stringify(b)) < 60 and pandoc.utils.stringify(b):match(':$') then
      pend:insert(b); altop = altop + 20     -- rótulo («Riesgos diagnósticos:»): va con lo que sigue
    else
      vuelca(#pend > 0 and 40 or 0); out:insert(b)
    end
  end
  vuelca(0)
  return out
end

-- «La trilogía» y el colofón van en cuerpo menor: son avisos, no capítulos, y
-- así no dejan una página con una sola línea.
local function Documento(d)
  local out, abierto = pandoc.List(), false
  for _, b in ipairs(d.blocks) do
    if b.t == 'Header' and b.level == 1 then
      if abierto then out:insert(raw('\\par\\endgroup')); abierto = false end
      out:insert(b)
      local t = pandoc.utils.stringify(b)
      if t:match('^La trilogía') or t:match('^Colofón') then out:insert(raw('\\begingroup\\small')); abierto = true end
    else out:insert(b) end
  end
  if abierto then out:insert(raw('\\par\\endgroup')) end
  d.blocks = out
  return d
end

return { { Meta = function(m)
    if m['caja-pt'] then CAJA = tonumber(pandoc.utils.stringify(m['caja-pt'])) end
    if m['caja-apaisada-pt'] then ALTO = tonumber(pandoc.utils.stringify(m['caja-apaisada-pt'])) end
  end },
  { traverse = 'topdown', CodeBlock = CodeBlock, Div = Div },
  { traverse = 'topdown', Code = Code, Str = Str, Header = Header },
  { Blocks = Blocks },
  { Pandoc = Documento } }
