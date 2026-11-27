#!/usr/bin/env python3
"""Genera las páginas HTML estáticas de la web en el repositorio."""
import math, os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figuras as fg

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://jofontji-lang.github.io/raices-de-la-ciencia/"
DESC = ("Etimologías matemáticas, de Josep Font Jiménez: de dónde vienen las palabras con que "
        "contamos, medimos y demostramos. Primer volumen de la serie «Raíces de la ciencia».")

# ---------------------------------------------------------------- SVG
def cubierta(s):
    marcas = []
    for i in range(72):
        a = i * 5 * math.pi / 180; r1 = 72; r2 = 66 if i % 6 == 0 else 69
        marcas.append(f'<line x1="{r1*math.cos(a):.2f}" y1="{r1*math.sin(a):.2f}" x2="{r2*math.cos(a):.2f}" y2="{r2*math.sin(a):.2f}"/>')
    return f'''<svg viewBox="0 0 340 488" role="img" aria-label="Cubierta de Etimologías matemáticas">
<defs><radialGradient id="cg{s}" cx="55%" cy="40%" r="75%"><stop offset="0" stop-color="#7E3526"/><stop offset=".6" stop-color="#6E2B1F"/><stop offset="1" stop-color="#4E1C13"/></radialGradient>
<pattern id="ry{s}" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="4" stroke="#D9C59B" stroke-width=".6" opacity=".55"/></pattern></defs>
<rect width="340" height="488" fill="url(#cg{s})"/>
<rect x="16" y="16" width="308" height="456" fill="none" stroke="#D9C59B" stroke-width="1.2"/>
<rect x="21" y="21" width="298" height="446" fill="none" stroke="#D9C59B" stroke-width=".5"/>
<g fill="#D9C59B"><path d="M16 16 l9 0 l-9 9z"/><path d="M324 16 l-9 0 l9 9z"/><path d="M16 472 l9 0 l-9 -9z"/><path d="M324 472 l-9 0 l9 -9z"/></g>
<text x="170" y="56" text-anchor="middle" fill="#D9C59B" font-family="Jost,Helvetica,sans-serif" font-size="9.5" letter-spacing="4">RAÍCES DE LA CIENCIA</text>
<text x="170" y="74" text-anchor="middle" fill="#D9C59B" font-family="'Cormorant Garamond',Georgia,serif" font-size="14">— I —</text>
<text x="170" y="128" text-anchor="middle" fill="#FBF6EC" font-family="'Cormorant Garamond',Georgia,serif" font-size="44" font-weight="500">Etimologías</text>
<text x="170" y="170" text-anchor="middle" fill="#D9C59B" font-family="'Cormorant Garamond',Georgia,serif" font-size="44" font-style="italic">matemáticas</text>
<text x="170" y="197" text-anchor="middle" fill="#FBF6EC" opacity=".8" font-family="'EB Garamond',Georgia,serif" font-size="10.5" font-style="italic">De dónde vienen las palabras con que</text>
<text x="170" y="211" text-anchor="middle" fill="#FBF6EC" opacity=".8" font-family="'EB Garamond',Georgia,serif" font-size="10.5" font-style="italic">contamos, medimos y demostramos</text>
<g transform="translate(170 318)" fill="none" stroke="#D9C59B">
<circle r="78" stroke-width=".8"/><circle r="72" stroke-width=".4"/>
<g stroke-width=".5">{"".join(marcas)}</g>
<rect x="-50.9" y="-50.9" width="101.8" height="101.8" stroke-width=".6"/>
<path d="M0 -72 L62.35 36 L-62.35 36 Z" stroke-width=".9"/>
<path d="M0 -72 L62.35 36 L-62.35 36 Z" fill="url(#ry{s})" stroke="none" opacity=".5"/>
<circle r="36" stroke-width=".6"/>
<line x1="-78" y1="0" x2="78" y2="0" stroke-width=".4" stroke-dasharray="2 3"/>
<line x1="0" y1="-78" x2="0" y2="78" stroke-width=".4" stroke-dasharray="2 3"/>
<circle r="2.2" fill="#D9C59B"/>
<circle cx="0" cy="-72" r="1.8" fill="#D9C59B"/><circle cx="62.35" cy="36" r="1.8" fill="#D9C59B"/><circle cx="-62.35" cy="36" r="1.8" fill="#D9C59B"/>
</g>
<text x="170" y="430" text-anchor="middle" fill="#FBF6EC" font-family="Jost,Helvetica,sans-serif" font-size="11" letter-spacing="3.5">JOSEP FONT JIMÉNEZ</text>
</svg>'''

def portada_img(r, ancho=600, eager=False):
    carga = 'eager' if eager else 'lazy'
    return (f'<picture><source type="image/webp" srcset="{r}assets/img/portada-600.webp 600w, {r}assets/img/portada-1084.webp 1084w" sizes="(max-width:720px) 70vw, 22rem">'
            f'<img src="{r}assets/img/portada-600.jpg" width="600" height="803" alt="Cubierta de Etimologías matemáticas, de Josep Font Jiménez" loading="{carga}" decoding="async"></picture>')

def libro3d(r, vivo=False, eager=False):
    return f'<div class="libro3d{" vivo" if vivo else ""}"><div class="tapa">{portada_img(r, eager=eager)}</div><div class="cantos"></div></div>'

def ga(r, nombre, clase='', vel=None, extra=''):
    """Grabado del libro usado como marca de agua (máscara teñida con el color del texto)."""
    v = f' data-vel="{vel}"' if vel is not None else ''
    return f'<div class="ga {clase}"{v} aria-hidden="true" style="-webkit-mask-image:url({r}assets/img/grabados/{nombre}.webp);mask-image:url({r}assets/img/grabados/{nombre}.webp){extra}"></div>'

def balanza(s, decorativa=False):
    aria = 'aria-hidden="true"' if decorativa else 'role="img" aria-label="Grabado de una balanza de dos platos"'
    return f'''<svg viewBox="0 0 400 330" {aria}>
<defs><pattern id="h1{s}" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="3" style="stroke:var(--tinta)" stroke-width=".55"/></pattern>
<pattern id="h2{s}" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(-40)"><line x1="0" y1="0" x2="0" y2="3" style="stroke:var(--tinta)" stroke-width=".45"/></pattern></defs>
<g style="stroke:var(--tinta)" fill="none" stroke-linecap="round">
<ellipse cx="200" cy="304" rx="110" ry="10" fill="url(#h2{s})" stroke-width=".8"/>
<path d="M150 300 L160 278 L240 278 L250 300 Z" fill="url(#h1{s})" stroke-width="1.1"/>
<path d="M192 278 L195 70 L205 70 L208 278 Z" fill="url(#h1{s})" stroke-width="1"/>
<circle cx="200" cy="58" r="9" fill="url(#h2{s})" stroke-width="1.1"/>
<path d="M200 40 L194 30 L206 30 Z" stroke-width="1"/>
<g transform="rotate(-7 200 66)">
<path d="M52 63 Q200 54 348 63 L348 69 Q200 60 52 69 Z" fill="url(#h1{s})" stroke-width="1.1"/>
<circle cx="52" cy="66" r="4" stroke-width="1"/><circle cx="348" cy="66" r="4" stroke-width="1"/>
<g stroke-width=".7"><line x1="52" y1="70" x2="22" y2="178"/><line x1="52" y1="70" x2="52" y2="178"/><line x1="52" y1="70" x2="82" y2="178"/>
<line x1="348" y1="70" x2="318" y2="178"/><line x1="348" y1="70" x2="348" y2="178"/><line x1="348" y1="70" x2="378" y2="178"/></g>
<path d="M12 178 Q52 214 92 178 Z" fill="url(#h2{s})" stroke-width="1.1"/>
<path d="M308 178 Q348 214 388 178 Z" fill="url(#h2{s})" stroke-width="1.1"/>
<text x="52" y="166" text-anchor="middle" stroke="none" style="fill:var(--ladrillo);font-family:var(--f-display)" font-style="italic" font-size="22">pendere</text>
<text x="348" y="166" text-anchor="middle" stroke="none" style="fill:var(--granate);font-family:var(--f-display)" font-size="22">pensar</text>
</g>
<path d="M196 92 L200 110 L204 92" stroke-width=".9"/>
</g></svg>'''

def astrolabio():
    C = 300; oro = '#D9C59B'; o = []
    o.append('<g class="gira">')
    for i, r in enumerate([292, 286, 240, 196, 150]):
        o.append(f'<circle cx="{C}" cy="{C}" r="{r}" fill="none" stroke="{oro}" stroke-width="{.8 if i<2 else .5}" opacity="{.55 if i<2 else .35}"/>')
    for d in range(0, 360, 2):
        a = d*math.pi/180; L = 14 if d % 10 == 0 else 6
        o.append(f'<line x1="{C+286*math.cos(a):.1f}" y1="{C+286*math.sin(a):.1f}" x2="{C+(286-L)*math.cos(a):.1f}" y2="{C+(286-L)*math.sin(a):.1f}" stroke="{oro}" stroke-width=".6" opacity=".5"/>')
    for d in range(0, 360, 30):
        a = (d-90)*math.pi/180; x = C+258*math.cos(a); y = C+258*math.sin(a)
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="middle" fill="{oro}" opacity=".55" font-size="11" font-family="Jost, sans-serif" letter-spacing="1" transform="rotate({d} {x:.1f} {y:.1f})">{d}°</text>')
    sect = [['LATÍN', ['cálculo','cociente','fracción','tangente','secante','raíz']],
            ['GRIEGO', ['hipotenusa','isósceles','diagonal','paralelo','geometría','polígono']],
            ['ÁRABE', ['álgebra','algoritmo','cifra','cero','guarismo','cenit']],
            ['INDOEUROPEO', ['ciento','dos','doble','mente','medir','pesar']]]
    for i, (nom, ws) in enumerate(sect):
        base = i*90-90; am = (base+45)*math.pi/180; xm = C+172*math.cos(am); ym = C+172*math.sin(am)
        o.append(f'<text x="{xm:.1f}" y="{ym:.1f}" text-anchor="middle" dominant-baseline="middle" fill="{oro}" font-size="10" letter-spacing="3" font-family="Jost, sans-serif" opacity=".75" transform="rotate({base+45+90} {xm:.1f} {ym:.1f})">{nom}</text>')
        a0 = base*math.pi/180
        o.append(f'<line x1="{C+150*math.cos(a0):.1f}" y1="{C+150*math.sin(a0):.1f}" x2="{C+286*math.cos(a0):.1f}" y2="{C+286*math.sin(a0):.1f}" stroke="{oro}" stroke-width=".6" opacity=".45"/>')
        for j, w in enumerate(ws):
            ang = base+7.5+j*15; ar = ang*math.pi/180; x = C+218*math.cos(ar); y = C+218*math.sin(ar)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="middle" fill="#FBF6EC" opacity=".72" font-size="13" font-style="italic" font-family="Cormorant Garamond, Georgia, serif" transform="rotate({ang+90} {x:.1f} {y:.1f})">{w}</text>')
    for k in range(12):
        a = k*30*math.pi/180
        o.append(f'<line x1="{C}" y1="{C}" x2="{C+150*math.cos(a):.1f}" y2="{C+150*math.sin(a):.1f}" stroke="{oro}" stroke-width=".4" opacity=".25"/>')
    o.append('</g>')
    return '<svg viewBox="0 0 600 600" aria-hidden="true">' + ''.join(o) + '</svg>'

def portada_prep(gr, glo):
    return f'''<svg viewBox="0 0 340 488" aria-hidden="true"><rect width="340" height="488" style="fill:var(--papel-3)"/><rect x="16" y="16" width="308" height="456" fill="none" style="stroke:var(--gris)" stroke-width=".8" stroke-dasharray="3 4"/><text x="170" y="60" text-anchor="middle" style="fill:var(--gris);font-family:var(--f-sans)" font-size="10" letter-spacing="4">RAÍCES DE LA CIENCIA</text><text x="170" y="270" text-anchor="middle" style="fill:var(--pizarra);font-family:var(--f-griego)" font-size="78">{gr}</text><text x="170" y="310" text-anchor="middle" style="fill:var(--gris);font-family:var(--f-texto)" font-style="italic" font-size="18">‘{glo}’</text><text x="170" y="440" text-anchor="middle" style="fill:var(--gris);font-family:var(--f-sans)" font-size="10" letter-spacing="3">EN PREPARACIÓN</text></svg>'''

MONOGRAMA = '''<svg viewBox="0 0 240 300" aria-hidden="true">
<g fill="none" stroke="#D9C59B" stroke-linecap="round">
<circle cx="120" cy="128" r="92" stroke-width=".8" opacity=".7"/><circle cx="120" cy="128" r="86" stroke-width=".4" opacity=".5"/>
<path d="M120 52 V160 M120 160 C100 172 86 186 76 204 M120 160 C140 172 154 186 164 204 M120 160 V214 M120 104 C104 94 90 94 78 100 M120 86 C136 76 150 76 162 82" stroke-width="2" opacity=".9"/>
</g>
<text x="120" y="262" text-anchor="middle" fill="#FBF6EC" font-family="'Cormorant Garamond',Georgia,serif" font-size="30" font-style="italic">Josep Font Jiménez</text>
<text x="120" y="286" text-anchor="middle" fill="#D9C59B" font-family="Jost,Helvetica,sans-serif" font-size="7.6" letter-spacing="2.2">PROFESOR DE MATEMÁTICAS · VALENCIA</text>
</svg>'''

MARCA_SVG = '<svg viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="16" fill="none" style="stroke:var(--granate)" stroke-width="1"/><path d="M17 5 V22 M17 22 C13 24 10 27 8 30 M17 22 C21 24 24 27 26 30 M17 22 V31 M17 14 C14 12 11 12 9 13 M17 11 C20 9 23 9 25 10" fill="none" style="stroke:var(--granate)" stroke-width="1.3" stroke-linecap="round"/></svg>'

TABLERO = '''<svg viewBox="0 0 300 220" role="img" aria-label="Tablero de contar con siete piedrecitas que forman el número 1312"><defs><pattern id="ht" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><line x1="0" y1="0" x2="0" y2="3" style="stroke:var(--tinta)" stroke-width=".4"/></pattern></defs><rect x="10" y="20" width="280" height="180" fill="url(#ht)" style="stroke:var(--tinta)" stroke-width="1.2"/><rect x="22" y="32" width="256" height="156" style="fill:var(--papel-2);stroke:var(--tinta)" stroke-width=".8"/><g style="stroke:var(--tinta)" stroke-width=".7"><line x1="22" y1="71" x2="278" y2="71"/><line x1="22" y1="110" x2="278" y2="110"/><line x1="22" y1="149" x2="278" y2="149"/><line x1="150" y1="32" x2="150" y2="188" stroke-dasharray="3 3"/></g><g style="font-family:var(--f-display);fill:var(--gris)" font-size="16" text-anchor="middle"><text x="264" y="66">M</text><text x="264" y="105">C</text><text x="264" y="144">X</text><text x="264" y="183">I</text></g><g style="fill:var(--ladrillo);stroke:var(--tinta)" stroke-width=".6"><circle cx="48" cy="71" r="8"/><circle cx="48" cy="110" r="8"/><circle cx="70" cy="110" r="8"/><circle cx="92" cy="110" r="8"/><circle cx="48" cy="149" r="8"/><circle cx="48" cy="188" r="8"/><circle cx="70" cy="188" r="8"/></g><text x="150" y="14" text-anchor="middle" style="font-family:var(--f-sans);fill:var(--gris)" font-size="9" letter-spacing="2">MCCCXII · 1312</text></svg>'''

# Volúmenes de la serie: añadir aquí los nuevos y regenerar.
VOLUMENES = [
    {'n': 'I', 'titulo': 'Etimologías matemáticas', 'sub': 'De dónde vienen las palabras con que contamos, medimos y demostramos', 'estado': 'En revisión final · 2027', 'ruta': 'libro/', 'gr': None, 'glo': None},
    {'n': 'II', 'titulo': 'Etimologías biológicas', 'sub': '', 'estado': 'En preparación', 'ruta': None, 'gr': 'βίος', 'glo': 'vida'},
    {'n': 'III', 'titulo': 'Etimologías físicas y químicas', 'sub': '', 'estado': 'En preparación', 'ruta': None, 'gr': 'φύσις', 'glo': 'naturaleza'},
]

TEMAS = ['Sentarse, pisar y viajar', 'Operar: conducir, dar y arrastrar', 'Estar, poner, lanzar, correr y seguir', 'Tesis y factor: poner, hacer e ir', 'Llevar, conducir y lanzar', 'El ángulo: curvar, rodilla y filo', 'Romper, separar y resolver', 'Plegar y cortar', 'Ciclos y giros', 'Tender, tocar y verter', 'Rodar, doblar y pulir', 'Experiencia, evidencia y serie', 'Teorema y demostración', 'Conocer, enseñar, escribir y mostrar', 'Medir, mirar y cronometrar', 'Razón y lógos: contar, leer y padecer', 'Decir y demostrar', 'Número y cantidad', 'Igual, recto, pesado, bueno: los adjetivos griegos', 'Semejante, mayor y menor', 'Medio, parte y forma', 'Recto, otro, junto y lleno', 'Orden y totalidad', 'Igualdad, peso y equilibrio', 'Los números', 'Curvas, piedras y astros', 'Cuerpos y estructuras', 'Árboles, raíces y escalas', 'Círculo, cuerda y foco', 'Línea, punto y superficie', 'La herencia árabe', 'Nombres propios y mitos', 'Artefactos: los nombres de los instrumentos', 'El gerundivo: lo que ha de ser']

# ---------------------------------------------------------------- piezas
NAV = [('libro', 'El libro'), ('explorador', 'Explorador'), ('muestra', 'Leer gratis'), ('serie', 'La serie'), ('palabra', 'Palabra de la semana'),
       ('docentes', 'Docentes'), ('autor', 'Autor'), ('contacto', 'Contacto')]

def cabecera(r, actual):
    links = ''.join(f'<a href="{r}{k}/"' + (' aria-current="page"' if k == actual else '') + f'>{t}</a>' for k, t in NAV)
    return f'''<a class="salto" href="#contenido">Saltar al contenido</a>
<header class="top">
  <div class="wrap">
    <a class="marca" href="{r or './'}" aria-label="Raíces de la ciencia, inicio">
      {MARCA_SVG}
      <span><b>Raíces de la ciencia</b><small>Josep Font Jiménez</small></span>
    </a>
    <div class="menu-der">
      <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
      <nav class="menu" id="menu" aria-label="Principal">{links}</nav>
      <a class="btn lleno mini" href="{r}libro/#comprar">Comprar</a>
    </div>
  </div>
</header>'''

def pie(r):
    vols = ''.join(f'<li><span>Vol. {v["n"]}</span>' + (f'<a href="{r}{v["ruta"]}">{v["titulo"]}</a>' if v['ruta'] else v['titulo']) + f'<small>{v["estado"]}</small></li>' for v in VOLUMENES)
    return f'''<footer>
  <div class="wrap">
    <div class="sello">
      <svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width=".8"/><circle cx="32" cy="32" r="26.5" fill="none" stroke="currentColor" stroke-width=".4"/><path d="M32 12 V42 M32 42 C25 45 20 49 17 54 M32 42 C39 45 44 49 47 54 M32 42 V56 M32 27 C27 23 22 23 18 25 M32 21 C37 17 42 17 46 19" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
      <div><b>Raíces de la ciencia</b><p>Una serie de divulgación de Josep Font Jiménez sobre el origen de las palabras de la ciencia.</p></div>
    </div>
    <div class="pie-sup">
      <div><h4>La serie</h4><ul class="vols">{vols}</ul></div>
      <div><h4>Leer y explorar</h4><ul><li><a href="{r}muestra/">Capítulo de muestra</a></li><li><a href="{r}explorador/">Explorador de palabras</a></li><li><a href="{r}palabra/">Palabra de la semana</a></li><li><a href="{r}libro/#comprar">Dónde comprarlo</a></li></ul></div>
      <div><h4>Información</h4><ul><li><a href="{r}docentes/">Para docentes</a></li><li><a href="{r}autor/">El autor</a></li><li><a href="{r}contacto/">Contacto y prensa</a></li></ul><ul class="redes" data-redes></ul></div>
    </div>
    <div class="pie-inf"><span>© <span data-anio>2026</span> Josep Font Jiménez. Textos, grabados y figuras de esta web, todos los derechos reservados.</span><span>Web sin cookies ni seguimiento</span></div>
  </div>
</footer>'''

AUTOR = {'@type': 'Person', '@id': SITE + 'autor/#persona', 'name': 'Josep Font Jiménez', 'jobTitle': 'Profesor de matemáticas de secundaria', 'url': SITE + 'autor/'}
SERIE = {'@type': 'BookSeries', '@id': SITE + 'serie/#serie', 'name': 'Raíces de la ciencia', 'author': {'@id': AUTOR['@id']}, 'inLanguage': 'es', 'url': SITE + 'serie/'}
LIBRO = {'@type': 'Book', '@id': SITE + 'libro/#libro', 'name': 'Etimologías matemáticas', 'alternativeHeadline': 'De dónde vienen las palabras con que contamos, medimos y demostramos',
         'author': {'@id': AUTOR['@id']}, 'inLanguage': 'es', 'isPartOf': {'@id': SERIE['@id']}, 'position': 1, 'url': SITE + 'libro/', 'image': SITE + 'assets/img/portada-1084.webp',
         'genre': 'Divulgación científica', 'about': ['Etimología', 'Matemáticas', 'Historia de la ciencia'],
         'description': 'Las palabras de las matemáticas agrupadas por familias de raíces indoeuropeas, latinas, griegas y árabes, en 34 capítulos.'}
WEB = {'@type': 'WebSite', '@id': SITE + '#web', 'name': 'Raíces de la ciencia', 'url': SITE, 'inLanguage': 'es', 'publisher': {'@id': AUTOR['@id']},
       'potentialAction': {'@type': 'SearchAction', 'target': SITE + 'explorador/?q={busqueda}', 'query-input': 'required name=busqueda'}}

def ld(actual, titulo, url):
    g = [WEB, AUTOR, SERIE, LIBRO]
    if actual != 'inicio':
        g.append({'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Raíces de la ciencia', 'item': SITE},
                                                                {'@type': 'ListItem', 'position': 2, 'name': titulo, 'item': url}]})
    if actual == 'explorador':
        g.append({'@type': 'DefinedTermSet', 'name': 'Léxico de Etimologías matemáticas', 'url': url, 'inLanguage': 'es', 'isPartOf': {'@id': LIBRO['@id']}})
    if actual == 'muestra':
        g.append({'@type': 'Chapter', 'name': 'Romper, separar y resolver', 'position': 7, 'isPartOf': {'@id': LIBRO['@id']}, 'url': url, 'isAccessibleForFree': True,
                  'encoding': {'@type': 'MediaObject', 'contentUrl': SITE + 'muestras/capitulo-07-romper-separar-y-resolver.pdf', 'encodingFormat': 'application/pdf'}})
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False) + '</script>'

PAGINAS_MAPA = []

def pagina(ruta, actual, titulo, desc, cuerpo, js=''):
    r = '/raices-de-la-ciencia/' if actual == '404' else '../' * ruta.count('/')
    url = SITE + ruta.replace('index.html', '')
    t = titulo if actual == 'inicio' else f'{titulo} · Raíces de la ciencia'
    html = f'''<!doctype html>
<html lang="es" data-raiz="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Josep Font Jiménez">
<meta name="theme-color" content="#6E2B1F">
<link rel="canonical" href="{url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Cubierta de Etimologías matemáticas, de Josep Font Jiménez">
{ld(actual, titulo, url) if actual != "404" else ""}
<meta property="og:type" content="{'book' if actual == 'libro' else 'website'}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Raíces de la ciencia">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/img/compartir.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}assets/img/icono.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/cormorant-garamond-latin-7a03ba.woff2" as="font" type="font/woff2" crossorigin>
{f'<link rel="preload" as="image" href="{r}assets/img/portada-600.webp" type="image/webp">' if actual in ("inicio", "libro") else ""}
<link rel="stylesheet" href="{r}assets/css/fuentes.css">
<link rel="stylesheet" href="{r}assets/css/estilo.css">
<script>document.documentElement.classList.add("js")</script>
<script src="{r}assets/js/config.js" defer></script>
<script src="{r}assets/js/web.js" defer></script>{js and f'\n<script src="{r}assets/js/{js}" defer></script>' or ''}
</head>
<body>
{cabecera(r, actual)}
<main id="contenido">
{cuerpo(r)}
</main>
{pie(r)}
</body>
</html>
'''
    if actual != '404': PAGINAS_MAPA.append(url)
    dest = os.path.join(OUT, ruta)
    os.makedirs(os.path.dirname(dest) or OUT, exist_ok=True)
    open(dest, 'w', encoding='utf-8').write(html)

# ---------------------------------------------------------------- bloques
def bloque_compra(r):
    return f'''<div class="compra">
  <article class="canal destacado" data-canal="amazon_papel"><p class="tienda">Amazon</p><h3>Tapa blanda</h3><p class="precio sin">Precio por anunciar</p><ul><li>17 × 24,4 cm, unas 450 páginas</li><li>Impresión bajo demanda</li><li>Envío desde Amazon</li></ul><a class="btn lleno" data-texto="Comprar en Amazon" aria-disabled="true">Próximamente</a></article>
  <article class="canal" data-canal="kindle"><p class="tienda">Amazon</p><h3>Ebook Kindle</h3><p class="precio sin">Precio por anunciar</p><ul><li>En color, con la maquetación del libro</li><li>Tabletas Fire y apps de Kindle (Android, iOS, Mac y PC)</li><li>No apto para Kindle de tinta electrónica</li></ul><a class="btn linea" data-texto="Comprar en Kindle" aria-disabled="true">Próximamente</a></article>
  <article class="canal" data-canal="pdf"><p class="tienda">Venta directa</p><h3>PDF en color</h3><p class="precio sin">Precio por anunciar</p><ul><li>El libro completo en PDF a todo color</li><li>Descarga inmediata</li><li>Se lee en cualquier ordenador o tableta</li></ul><a class="btn linea" data-texto="Comprar el PDF" aria-disabled="true">Próximamente</a></article>
  <article class="canal" data-canal="google_play"><p class="tienda">Google Play Libros</p><h3>Ebook</h3><p class="precio sin">Precio por anunciar</p><ul><li>En color, con la maquetación del libro</li><li>App de Google Play Libros y navegador</li></ul><a class="btn linea" data-texto="Ver en Google Play" aria-disabled="true">Próximamente</a></article>
</div>
<p class="nota-compra">El libro está en revisión final y saldrá en 2027. Cuando esté a la venta, estos botones llevarán directamente a cada tienda.</p>'''

def bloque_pds():
    return f'''<div class="pds"><div class="izq"><p class="eyebrow">Semana 1 · Latín</p><p class="voz">cálculo</p><p class="pron">CÁL·CU·LO · SUSTANTIVO MASCULINO</p><p class="cadena"><span class="lat">calx, calcis</span><span class="glo">‘piedra caliza’</span><span class="fl">⟶</span><span class="lat">calculus</span><span class="glo">‘piedrecita’</span><span class="fl">⟶</span><span>cálculo</span></p><p>Para contar, los romanos movían piedrecitas sobre un tablero. Cada una era un <span class="lat">calculus</span>, diminutivo de <span class="lat">calx</span>, la piedra caliza. Quien hacía las cuentas era el <span class="lat">calculator</span>.</p><p style="color:var(--tinta-suave)">La palabra dejó atrás las piedras, pero no del todo: los médicos siguen llamando cálculos a las piedras del riñón. De la misma raíz vienen <em>cal</em> y <em>calcio</em>.</p></div><figure class="der" style="margin:0">{TABLERO}<figcaption>Tablero de contar: 1312 con siete piedrecitas</figcaption></figure></div>'''

def bloque_estante(r):
    out = []
    for v in VOLUMENES:
        if v['ruta']:
            port = f'<a href="{r}{v["ruta"]}" style="display:grid;justify-items:center;width:100%" aria-label="{v["titulo"]}"><div class="portadita">{portada_img(r)}</div></a>'
            cls = ''
        else:
            port = f'<div class="portadita">{portada_prep(v["gr"], v["glo"])}</div>'
            cls = ' prep'
        out.append(f'<article class="volumen"><p class="n">Volumen {v["n"]}</p>{port}<h3>{v["titulo"]}</h3><span class="estado{cls}">{v["estado"]}</span></article>')
    return '<div class="estante">' + ''.join(out) + '</div>'

def bloque_docentes(r):
    return f'''<div class="docentes">
<article class="docente"><svg viewBox="0 0 52 52" fill="none" style="stroke:var(--granate)" stroke-width="1.2" aria-hidden="true"><rect x="10" y="6" width="32" height="40"/><path d="M16 16h20M16 22h20M16 28h14M16 36h8"/></svg><h3>Fichas didácticas</h3><p>Una ficha gratuita por capítulo, con actividades breves a partir de cada familia de raíces.</p><span class="mas">Próximamente</span></article>
<article class="docente"><svg viewBox="0 0 52 52" fill="none" style="stroke:var(--granate)" stroke-width="1.2" aria-hidden="true"><rect x="6" y="8" width="40" height="26"/><path d="M26 34v10M18 44h16M12 16l8 10 6-6 8 8"/></svg><h3>Charlas en el aula</h3><p>Charlas para alumnado y profesorado sobre el origen del vocabulario matemático, en institutos y congresos.</p><a class="mas" href="{r}contacto/">Pedir una charla</a></article>
<article class="docente"><svg viewBox="0 0 52 52" fill="none" style="stroke:var(--granate)" stroke-width="1.2" aria-hidden="true"><path d="M8 44V12M18 44V8M28 44V14M38 44l-6-30 8-2 6 30z"/><path d="M4 44h44"/></svg><h3>Para la biblioteca</h3><p>Ejemplares para la biblioteca del centro y para los departamentos de matemáticas.</p><a class="mas" href="{r}contacto/">Consultar</a></article>
</div>'''

def bloque_boletin(r=''):
    return f'''<section class="boletin">
  {ga(r, 'telar', 'der', vel=-0.12)}
  <span class="letra" aria-hidden="true">λ</span>
  <div class="wrap">
    <div>
      <p class="eyebrow" style="color:var(--oro)">Boletín</p>
      <h2 style="margin-top:.9rem">Una palabra por semana, <em>en tu correo</em></h2>
      <p>Una etimología breve con su figura, y aviso cuando salga cada volumen de la serie. Sin publicidad, y puedes darte de baja cuando quieras.</p>
    </div>
    <div>
      <form class="suscripcion">
        <input type="email" name="email" placeholder="Tu correo electrónico" aria-label="Correo electrónico" autocomplete="email" required>
        <button class="btn claro" type="submit">Suscribirme</button>
      </form>
      <p class="ok" hidden role="status"></p>
    </div>
  </div>
</section>'''

CINTA_PALABRAS = [('álgebra','al-ŷabr'),('cálculo','calculus'),('hipotenusa','ὑποτείνουσα'),('cero','ṣifr'),('geometría','γεωμετρία'),('fracción','fractio'),('algoritmo','al-Juarismi'),('isósceles','ἰσοσκελής'),('cociente','quotiens'),('pensar','pensare'),('tangente','tangens'),('diagonal','διαγώνιος')]

def cinta():
    h = ''.join(f'<span><b>{a}</b><i>←</i><span>{b}</span></span>' for a, b in CINTA_PALABRAS)
    return f'<div class="cinta" aria-hidden="true"><div class="pista">{h}{h}</div></div>'

def cab_vista(eyebrow, h1, entrada='', grabado='', r='', miga=None):
    e = f'<p class="entrada revela r2">{entrada}</p>' if entrada else ''
    g = ga(r, grabado, 'der-cab', vel=-0.12) if grabado else ''
    m = miga or re.sub(r'<[^>]+>', '', h1)
    nav = f'<nav class="migas" aria-label="Estás en"><a href="{r or "./"}">Raíces de la ciencia</a><span aria-hidden="true">›</span><span aria-current="page">{m}</span></nav>'
    return f'<section class="cab-vista">{g}<div class="wrap">{nav}<p class="eyebrow revela">{eyebrow}</p><h1 class="revela r1">{h1}</h1>{e}<div class="filete" aria-hidden="true"><svg viewBox="0 0 120 12"><path d="M0 6h48M72 6h48" stroke="currentColor" stroke-width=".8"/><circle cx="60" cy="6" r="3.2" fill="none" stroke="currentColor"/><circle cx="51" cy="6" r="1.2" fill="currentColor"/><circle cx="69" cy="6" r="1.2" fill="currentColor"/></svg></div></div></section>'

PLIEGO = '''<div class="pliego" role="img" aria-label="Maqueta de una doble página del libro: apertura de capítulo y página con cuadro de raíces, definición y nota al margen">
  <div class="pagina">
    <div class="folio"><span>Etimologías matemáticas</span><span>Capítulo</span></div>
    <p class="cap">Capítulo</p>
    <h3>Igualdad, peso y equilibrio</h3>
    <div class="lamina">BALANZA</div>
    <p class="epigrafe">Omnia in mensura et numero et pondere disposuisti.<small>Sabiduría, 11</small></p>
  </div>
  <div class="pagina">
    <div class="folio"><span>Igualdad, peso y equilibrio</span><span></span></div>
    <div class="dos-col">
      <div style="display:grid;gap:1rem;min-width:0">
        <div class="cuadro-raiz">
          <span class="t">Cuadro de raíces · <i style="text-transform:none;letter-spacing:0;font-family:'EB Garamond',serif;font-size:.85rem">pendere</i></span>
          <table>
            <tr><td>pendere</td><td>colgar, pesar</td></tr>
            <tr><td>pensare</td><td>pesar con cuidado → <b>pensar</b>, <b>pesar</b></td></tr>
            <tr><td>pendulus</td><td>que cuelga → <b>péndulo</b></td></tr>
            <tr><td>compensare</td><td>equilibrar los platos → <b>compensar</b></td></tr>
          </table>
        </div>
        <p>Lo que cuelga está <em>pendiente</em>. La palabra pasó a nombrar una cuesta y, en geometría, la inclinación de una recta.</p>
        <div class="definicion"><b>Definición</b><i>Pendiente</i> de una recta: cociente entre lo que sube y lo que avanza, <span style="white-space:nowrap">m = Δy / Δx</span>.</div>
      </div>
      <aside class="margen-pag">
        <svg viewBox="0 0 120 120" aria-hidden="true"><g fill="none" stroke="#2B2522" stroke-width=".8"><line x1="10" y1="110" x2="110" y2="110"/><line x1="10" y1="110" x2="10" y2="10"/><line x1="18" y1="100" x2="104" y2="28" stroke="#A6402C" stroke-width="1.3"/><path d="M50 73 H80 V48" stroke-dasharray="2 2"/></g><text x="64" y="84" font-size="9" fill="#7D7064" font-family="EB Garamond,serif" font-style="italic">Δx</text><text x="84" y="64" font-size="9" fill="#7D7064" font-family="EB Garamond,serif" font-style="italic">Δy</text></svg>
        <p><i>Libra</i> era la balanza romana, y también una unidad de peso. De ahí la abreviatura <i>lb</i>.</p>
      </aside>
    </div>
  </div>
</div>
<div class="anotaciones"><span class="llamada">Apertura con cuadro y cita</span><span class="llamada">Cuadro de raíces</span><span class="llamada">Definición</span><span class="llamada">Nota al margen</span></div>'''

# ---------------------------------------------------------------- páginas
FLOTAN = [('pensare', 8, 14, 0, ''), ('γεωμετρία', 72, 10, 3, 'gr'), ('calculus', 16, 78, 6, ''), ('al-ŷabr', 84, 70, 9, ''),
          ('ὑποτείνουσα', 44, 88, 12, 'gr'), ('fractio', 58, 22, 15, ''), ('ṣifr', 30, 40, 18, ''), ('μάθημα', 90, 38, 5, 'gr'),
          ('quotiens', 4, 56, 11, ''), ('radix', 66, 56, 14, '')]

ROTA = [('álgebra', 'al-ŷabr'), ('cálculo', 'calculus'), ('hipotenusa', 'ὑποτείνουσα'), ('cero', 'ṣifr'), ('geometría', 'γῆ + μέτρον'), ('pensar', 'pensare')]

SALAS = [('I', 'El libro', 'Treinta y cuatro historias', 'libro/', 'kepler'),
         ('II', 'La palabra', 'Una etimología por semana', 'palabra/', 'lira'),
         ('III', 'La serie', 'Raíces de cada ciencia', 'serie/', 'capitel_jonico'),
         ('IV', 'Docentes', 'Las palabras se enseñan', 'docentes/', 'pitagoras_campanas'),
         ('V', 'El autor', 'Sin inventar nada', 'autor/', 'laurel')]


APERTURAS = [1, 2, 4, 6, 7, 8, 11, 14, 16, 21, 22, 24, 25, 26, 27, 29, 30]

def galeria(r):
    def tarjeta(n):
        return (f'<figure class="apertura"><img src="{r}assets/img/aperturas/cap{n:02d}.webp" alt="" loading="lazy" decoding="async">'
                f'<figcaption><span>Capítulo {n}</span>{TEMAS[n-1]}</figcaption></figure>')
    t = ''.join(tarjeta(n) for n in APERTURAS)
    return f'''<section class="galeria" aria-label="Aperturas de capítulo">
  <div class="wrap">
    <div class="cabecera-sec claro">
      <div><p class="eyebrow">Las aperturas</p><h2>Cada capítulo se abre <em>con un cuadro</em></h2></div>
      <p>Una pintura, un grabado o una lámina antigua abre cada historia, con una cita que la acompaña.</p>
    </div>
  </div>
  <div class="carril"><div class="pista-gal">{t}{t.replace('<figure class="apertura">', '<figure class="apertura" aria-hidden="true">')}</div></div>
</section>'''


def inicio(r):
    pliego = PLIEGO.replace('BALANZA', balanza('p', decorativa=True))
    flotan = ''.join(f'<span class="{c}" style="left:{x}%;top:{y}%;animation-delay:-{d}s;font-size:{1.1 + (i % 3) * .35:.2f}rem">{w}</span>'
                     for i, (w, x, y, d, c) in enumerate(FLOTAN))
    rota = ''.join(f'<span{" class=\"on\"" if i == 0 else ""}><b>{a}</b> <i>←</i> <i>{b}</i></span>' for i, (a, b) in enumerate(ROTA))
    salas = ''.join(f'<a class="sala revela r{i % 5}" href="{r}{h}"><span class="num">{n}</span><h3>{t}</h3><p>{sub}</p><span class="entrar">Entrar →</span>'
                    f'<div class="fig ga" style="-webkit-mask-image:url({r}assets/img/grabados/{g}.webp);mask-image:url({r}assets/img/grabados/{g}.webp)"></div></a>' for i, (n, t, sub, h, g) in enumerate(SALAS))
    return f'''
<section class="heroe portada">
  <div class="marco-cub" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  {ga(r, 'sagitario', 'heroe-ga', vel=0.18)}
  <div class="flotan" aria-hidden="true">{flotan}</div>
  <div class="wrap">
    <div class="titular">
      <p class="serie aparece"><span>Raíces de la ciencia</span><b>Volumen I</b></p>
      <h1 class="aparece d1"><span class="h-a">Etimologías</span> <em class="h-b">matemáticas</em></h1>
      <p class="sub aparece d2">De dónde vienen las palabras con que contamos, medimos y demostramos.</p>
      <p class="firma-h aparece d2">Josep Font Jiménez</p>
      <p class="rotulo aparece d2" aria-hidden="true"><span class="rotador">{rota}</span></p>
      <div class="acciones aparece d3">
        <a class="btn claro" href="{r}libro/">Descubrir el libro <span class="flecha">→</span></a>
        <a class="btn linea-clara" href="{r}muestra/">Leer un capítulo gratis</a>
      </div>
    </div>
    <div class="escena">
      <div class="halo" aria-hidden="true"></div>
      <div class="astrolabio" aria-hidden="true">{astrolabio()}</div>
      {libro3d(r, vivo=True, eager=True)}
    </div>
  </div>
  <dl class="colofon aparece d3">
    <div><dt>Capítulos</dt><dd>34</dd></div>
    <div><dt>Términos definidos</dt><dd>819</dd></div>
    <div><dt>Árboles de raíces</dt><dd>86</dd></div>
    <div><dt>Publicación</dt><dd>2027</dd></div>
  </dl>
</section>

{cinta()}

<section class="banda ancla" id="indice">
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Índice</p><h2>Cinco <em>puertas</em></h2></div>
      <p>Cada palabra de las matemáticas guarda dentro una imagen antigua. Elige por dónde entrar.</p>
    </div>
    <nav class="indice-salas" aria-label="Secciones">{salas}</nav>
  </div>
</section>

<section class="laboratorio">
  {ga(r, 'kepler', 'der', vel=-0.12)}
  <div class="wrap lab">
    <div class="revela">
      <p class="eyebrow">Laboratorio</p>
      <h2>Pregúntale al libro <em>de dónde viene una palabra</em></h2>
      <p>819 términos con su etimología y su definición, 86 árboles de raíces. Gratis, para clase o por curiosidad.</p>
    </div>
    <form class="lab-busca revela r2" action="{r}explorador/" method="get" role="search">
      <label><span class="vh">Palabra</span><input name="q" type="search" placeholder="Escribe una palabra: tangente, cálculo, álgebra…" required></label>
      <button class="btn claro" type="submit">Explorar <span class="flecha">→</span></button>
      <p class="lab-ej">Prueba con <a href="{r}explorador/#t=algoritmo">algoritmo</a>, <a href="{r}explorador/#t=trapecio">trapecio</a>, <a href="{r}explorador/#t=parábola">parábola</a> o <a href="{r}explorador/#t=seno">seno</a>.</p>
    </form>
  </div>
</section>

<section class="banda tostada">
  {ga(r, 'statera', 'izq', vel=-0.1)}
  <div class="wrap tesis">
    <figure class="lienzo revela" style="margin:0">
      <div class="marco"><img src="{r}assets/img/aperturas/cap24.webp" alt="Apertura del capítulo 24: una mujer sostiene una balanza ante una mesa" loading="lazy" decoding="async" data-vel="-0.05"></div>
      <figcaption>Apertura del capítulo 24 · <i>Igualdad, peso y equilibrio</i></figcaption>
    </figure>
    <div class="revela r2">
      <p class="eyebrow">El hilo conductor</p>
      <h2>Pensar es pesar</h2>
      <div class="cuerpo">
        <p>En latín, <span class="lat">pendere</span> era colgar algo de la balanza para saber cuánto pesaba. De ahí salió <span class="lat">pensare</span>, pesar con cuidado, y de ahí nuestro <em>pensar</em>: poner las razones en los platos y ver hacia dónde se inclinan.</p>
        <p>Las matemáticas están llenas de palabras así, que guardan dentro una imagen antigua. Este libro las agrupa por familias de raíces, no por orden alfabético, y cuenta cada familia como una historia.</p>
      </div>
      <div class="cita">
        <p>Omnia in mensura et numero et pondere disposuisti.</p>
        <small>Libro de la Sabiduría, 11 · «Todo lo dispusiste con medida, número y peso»</small>
      </div>
    </div>
  </div>
</section>

{galeria(r)}

<section class="panorama dibuja-grupo" aria-label="Curvas con nombre">
  <div class="tira" data-vel="-0.35" data-eje="x">{fg.panorama_curvas()}</div>
  <div class="wrap revela">
    <span class="eyebrow">Curvas con nombre</span>
    <blockquote>Cada curva tiene un nombre, y cada nombre, una historia.</blockquote>
    <cite>Espiral, cicloide, lemniscata, cardioide, catenaria… del apéndice del libro</cite>
  </div>
</section>

<section class="banda ancla" id="muestra">
  {ga(r, 'kepler2', 'der', vel=0.12)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Dentro del libro</p><h2>Cada capítulo, <em>una historia</em></h2></div>
      <p>Apertura con un cuadro y una cita, cuadros de raíces, definiciones, figuras hechas a medida y una columna de notas al margen con anécdotas y grabados, al estilo de los diccionarios ilustrados antiguos.</p>
    </div>
    <div class="revela">{pliego}</div>
    <div class="acciones" style="justify-content:center;margin-top:2.2rem"><a class="btn lleno" href="{r}muestra/">Leer el capítulo 7 completo <span class="flecha">→</span></a></div>
    <div class="cifras-g revela">
      <div><b data-cuenta="34">34</b><span>capítulos</span></div>
      <div><b data-cuenta="4">4</b><span>familias de raíces</span></div>
      <div><b data-cuenta="450">450</b><span>páginas, aprox.</span></div>
      <div><b data-cuenta="3">3</b><span>apéndices</span></div>
    </div>
  </div>
</section>

<section class="banda tostada">
  {ga(r, 'anfora', 'der', vel=-0.14)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Las cuatro familias</p><h2>De la raíz <em>a la pizarra</em></h2></div>
      <p>Indoeuropeas, latinas, griegas y árabes. Elige una familia y sigue el camino de cada raíz hasta las palabras que usamos hoy en clase.</p>
    </div>
    <div class="pestanas" role="tablist" aria-label="Familias de raíces" id="pestanas"></div>
    <div class="familias revela" id="familias" role="tabpanel"></div>
  </div>
</section>

<section class="panorama foto" aria-label="Geometría">
  <div class="fondo" data-vel="-0.18"><img src="{r}assets/img/aperturas/cap15.webp" alt="" loading="lazy" decoding="async"></div>
  <div class="wrap revela">
    <span class="eyebrow">Geometría · <span class="gr" style="color:inherit">γῆ + μέτρον</span></span>
    <blockquote>Medir la tierra</blockquote>
    <cite>En Egipto, los tensadores de cuerda volvían a medir los campos después de cada crecida del Nilo</cite>
  </div>
</section>

<section class="banda">
  {ga(r, 'lira', 'izq', vel=0.1)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Palabra de la semana</p><h2>Una palabra, <em>una historia</em></h2></div>
      <p>Cada semana, una etimología breve con su figura. En la web, en el boletín y en redes.</p>
    </div>
    <div class="revela">{bloque_pds()}</div>
    <div class="acciones" style="margin-top:2rem"><a class="btn linea" href="{r}palabra/">Más palabras <span class="flecha">→</span></a></div>
  </div>
</section>

<section class="panorama grabados-friso" aria-label="Grabados del libro">
  <div class="tira friso" data-vel="0.3" data-eje="x">{''.join(ga(r, g, 'item') for g in ['ancla','capitel_jonico','sagitario','kepler','lira','statera','telar','laurel','pavo','argos','catedral','anfora','pitagoras_campanas','kepler2'])}</div>
  <div class="wrap revela">
    <span class="eyebrow">Notas al margen</span>
    <blockquote>Un ancla, una lira, una balanza: detrás de cada palabra, un objeto.</blockquote>
    <cite>Grabados de las notas al margen del libro</cite>
  </div>
</section>

<section class="banda tostada ancla" id="comprar">
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Formatos</p><h2>En papel, <em>o en pantalla</em></h2></div>
      <p>En tapa blanda o en ebook a color en Amazon, en PDF directamente desde esta web y en Google Play Libros.</p>
    </div>
    <div class="revela">{bloque_compra(r)}</div>
  </div>
</section>

<section class="banda">
  {ga(r, 'catedral', 'der', vel=-0.1)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">La serie</p><h2>Raíces <em>de la ciencia</em></h2></div>
      <p>Cada ciencia tiene su vocabulario y cada palabra su historia. La serie las recorre ciencia por ciencia, con el mismo método y el mismo cuidado.</p>
    </div>
    <div class="revela">{bloque_estante(r)}</div>
  </div>
</section>

<section class="banda tostada">
  <div class="wrap autor">
    <div class="monograma revela">{MONOGRAMA}</div>
    <div class="revela r2">
      <p class="eyebrow">El autor</p>
      <blockquote style="margin-top:1rem">Contar la historia de las palabras y de las ideas a partir de las fuentes, sin inventar.</blockquote>
      <div class="bio">
        <p>Josep Font Jiménez es profesor de matemáticas de secundaria en Valencia, con más de veinte años en el aula. <em>Etimologías matemáticas</em> es el primer volumen de la serie «Raíces de la ciencia».</p>
      </div>
      <div class="acciones" style="margin-top:1.6rem"><a class="btn linea" href="{r}autor/">Más sobre el autor</a></div>
    </div>
  </div>
</section>

<section class="banda">
  {ga(r, 'pitagoras_campanas', 'izq', vel=0.12)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Para docentes</p><h2>Las palabras <em>también se enseñan</em></h2></div>
      <p>Saber de dónde viene <em>hipotenusa</em> ayuda a entender qué es. Material para llevar las etimologías al aula de secundaria y bachillerato.</p>
    </div>
    <div class="revela">{bloque_docentes(r)}</div>
  </div>
</section>

{bloque_boletin(r)}
'''

def libro(r):
    return f'''
{cab_vista('Raíces de la ciencia · Volumen I', 'Etimologías <em>matemáticas</em>', 'De dónde vienen las palabras con que contamos, medimos y demostramos.', 'kepler', r)}
<section class="banda"><div class="wrap ficha-libro">
  <div class="lado">
    {libro3d(r, eager=True)}
    <dl class="datos">
      <dt>Autor</dt><dd>Josep Font Jiménez</dd>
      <dt>Serie</dt><dd>Raíces de la ciencia, vol. I</dd>
      <dt>Capítulos</dt><dd>34, más apéndices</dd>
      <dt>Páginas</dt><dd>unas 450 (17 × 24,4 cm)</dd>
      <dt>Publicación</dt><dd>2027</dd>
    </dl>
    <div class="acciones"><a class="btn lleno" href="#comprar">Dónde comprarlo</a></div>
  </div>
  <div class="texto">
    <p style="font-family:var(--f-display);font-size:1.6rem;line-height:1.35;color:var(--tinta)">Las matemáticas tienen su propio vocabulario, y casi todo viene de otras lenguas: del latín, del griego, del árabe y, más atrás, del indoeuropeo.</p>
    <p>Este libro reúne esas palabras por familias de raíces. Cada capítulo cuenta una familia como una historia, desde la raíz hasta el término que usamos hoy en clase. El hilo que lo recorre está en una sola palabra: <span class="lat">pensare</span>, en latín, era pesar.</p>
    <p>Cada capítulo se abre con un cuadro y una cita, y sigue con cuadros de raíces, las definiciones de los términos matemáticos, figuras hechas a medida y una columna de notas al margen con anécdotas y grabados. Termina con un resumen. Al final, apéndices con curvas con nombre, superficies notables y el alfabeto griego, una bibliografía con fuentes primarias y un índice alfabético.</p>
    <h2>Para quién es</h2>
    <p>Para el profesorado y el alumnado de secundaria y bachillerato, para quien estudia matemáticas o humanidades, para quien prepara oposiciones y para cualquiera a quien le guste saber de dónde vienen las palabras.</p>
    <h2 id="capitulos" class="ancla">Los 34 capítulos</h2>
    <ol class="indice completo"><li><span class="nc">01</span>Sentarse, pisar y viajar</li><li><span class="nc">02</span>Operar: conducir, dar y arrastrar</li><li><span class="nc">03</span>Estar, poner, lanzar, correr y seguir</li><li><span class="nc">04</span>Tesis y factor: poner, hacer e ir</li><li><span class="nc">05</span>Llevar, conducir y lanzar</li><li><span class="nc">06</span>El ángulo: curvar, rodilla y filo</li><li><span class="nc">07</span>Romper, separar y resolver</li><li><span class="nc">08</span>Plegar y cortar</li><li><span class="nc">09</span>Ciclos y giros</li><li><span class="nc">10</span>Tender, tocar y verter</li><li><span class="nc">11</span>Rodar, doblar y pulir</li><li><span class="nc">12</span>Experiencia, evidencia y serie</li><li><span class="nc">13</span>Teorema y demostración</li><li><span class="nc">14</span>Conocer, enseñar, escribir y mostrar</li><li><span class="nc">15</span>Medir, mirar y cronometrar</li><li><span class="nc">16</span>Razón y lógos: contar, leer y padecer</li><li><span class="nc">17</span>Decir y demostrar</li><li><span class="nc">18</span>Número y cantidad</li><li><span class="nc">19</span>Igual, recto, pesado, bueno: los adjetivos griegos</li><li><span class="nc">20</span>Semejante, mayor y menor</li><li><span class="nc">21</span>Medio, parte y forma</li><li><span class="nc">22</span>Recto, otro, junto y lleno</li><li><span class="nc">23</span>Orden y totalidad</li><li><span class="nc">24</span>Igualdad, peso y equilibrio</li><li><span class="nc">25</span>Los números</li><li><span class="nc">26</span>Curvas, piedras y astros</li><li><span class="nc">27</span>Cuerpos y estructuras</li><li><span class="nc">28</span>Árboles, raíces y escalas</li><li><span class="nc">29</span>Círculo, cuerda y foco</li><li><span class="nc">30</span>Línea, punto y superficie</li><li><span class="nc">31</span>La herencia árabe</li><li><span class="nc">32</span>Nombres propios y mitos</li><li><span class="nc">33</span>Artefactos: los nombres de los instrumentos</li><li><span class="nc">34</span>El gerundivo: lo que ha de ser</li></ol>
    <p style="color:var(--tinta-suave)">Y al final, apéndices con curvas con nombre, superficies notables y el alfabeto griego, bibliografía con fuentes primarias e índice alfabético.</p>
    <div class="formato" style="background:var(--papel-2);margin-top:1.5rem"><h3>Capítulo de muestra</h3><p style="color:var(--tinta-suave)">El capítulo 7, <i>Romper, separar y resolver</i>, completo y gratis: léelo aquí o descárgalo en PDF.</p><div class="acciones"><a class="btn lleno" href="{r}muestra/">Leer el capítulo <span class="flecha">→</span></a><a class="btn linea" href="{r}muestras/capitulo-07-romper-separar-y-resolver.pdf" download>Descargar PDF</a></div></div>
  </div>
</div></section>
<section class="banda tostada ancla" id="comprar"><div class="wrap">
  <div class="cabecera-sec">
    <div><p class="eyebrow">Dónde comprarlo</p><h2>Elige <em>tu formato</em></h2></div>
    <p>La tapa blanda se imprime bajo demanda y la envía Amazon. Las versiones digitales conservan el color y la maquetación del libro.</p>
  </div>
  {bloque_compra(r)}
</div></section>
'''

def serie(r):
    return f'''
{cab_vista('La serie', 'Raíces <em>de la ciencia</em>', 'Cada ciencia tiene su vocabulario y cada palabra su historia. Familias de raíces, fuentes primarias y figuras hechas a medida, ciencia por ciencia.', 'capitel_jonico', r)}
<section class="banda"><div class="wrap">{bloque_estante(r)}</div></section>
<section class="banda tostada"><div class="wrap tesis">
  <div>
    <p class="eyebrow">El método</p>
    <h2 style="font-size:clamp(2.4rem,5vw,4rem)">Por familias, <em style="font-style:italic">no por orden alfabético</em></h2>
  </div>
  <div class="prosa">
    <p>Un diccionario ordena las palabras por su primera letra. Esta serie las ordena por su origen: todas las que salen de una misma raíz van juntas, y así se ve cómo una imagen antigua, como la de pesar en una balanza o la de romper un palo, ha dado nombre a varias ideas a la vez.</p>
    <p>Cada volumen sigue el mismo método, con las fuentes a la vista y las figuras hechas a medida. Después de las matemáticas vendrán la biología, y la física y la química.</p>
  </div>
</div></section>
'''

PALABRAS = [('Árabe', 'álgebra', 'Del árabe <span class="ar">al-ŷabr</span>, ‘la reducción, la restauración’. Viene del título del tratado de al-Juarismi.'),
            ('Griego', 'hipotenusa', 'Del griego <span class="gr">ὑποτείνουσα</span>, ‘la que se tiende por debajo’ del ángulo recto.'),
            ('Latín', 'cociente', 'Del latín <span class="lat">quotiens</span>, ‘cuántas veces’. Cuántas veces cabe el divisor.'),
            ('Árabe', 'algoritmo', 'Del nombre de al-Juarismi, latinizado como <span class="lat">Algorismus</span>.')]

def palabra(r):
    arch = ''.join(f'<article><p class="n">{o}</p><h3 style="font-size:1.9rem;color:var(--granate)">{w}</h3><p>{t}</p></article>' for o, w, t in PALABRAS)
    return f'''
{cab_vista('Palabra de la semana', 'Una palabra, <em>una historia</em>', 'Una etimología breve cada semana, con su figura y el enlace al capítulo del libro donde se cuenta entera.', 'lira', r)}
<section class="banda"><div class="wrap">
  {bloque_pds()}
  <h2 style="font-size:2.4rem;margin-top:4.5rem">Otras palabras</h2>
  <div class="archivo">{arch}</div>
</div></section>
{bloque_boletin(r)}
'''

def docentes(r):
    return f'''
{cab_vista('Para docentes', 'Las palabras <em>también se enseñan</em>', 'Saber de dónde viene <i>hipotenusa</i> o <i>cociente</i> ayuda a entender qué significan. Material para el aula de secundaria y bachillerato.', 'pitagoras_campanas', r)}
<section class="banda"><div class="wrap">{bloque_docentes(r)}</div></section>
<section class="banda tostada"><div class="wrap tesis">
  <div>
    <p class="eyebrow">En clase</p>
    <h2 style="font-size:clamp(2.4rem,5vw,4rem)">Una palabra <em style="font-style:italic">abre la lección</em></h2>
  </div>
  <div class="prosa">
    <p>Cuando el alumnado descubre que <em>cálculo</em> era una piedrecita o que <em>isósceles</em> quiere decir ‘de piernas iguales’, la definición deja de ser una fórmula que memorizar y se convierte en una imagen que se recuerda.</p>
    <p>Si das clase y quieres usar el libro en el aula, organizar una charla o pedir ejemplares para la biblioteca, escríbeme.</p>
    <div class="acciones" style="margin-top:.6rem"><a class="btn lleno" href="{r}contacto/">Escribir al autor <span class="flecha">→</span></a></div>
  </div>
</div></section>
'''

def autor(r):
    return f'''
{cab_vista('El autor', 'Josep Font <em>Jiménez</em>', 'Profesor de matemáticas de secundaria en Valencia y autor de la serie «Raíces de la ciencia».', 'laurel', r)}
<section class="banda"><div class="wrap autor">
  <div class="monograma">{MONOGRAMA}</div>
  <div>
    <blockquote>Contar la historia de las palabras y de las ideas a partir de las fuentes, sin inventar.</blockquote>
    <div class="bio">
      <p>Profesor de matemáticas de secundaria en Valencia, con más de veinte años de docencia.</p>
      <p>Escribe divulgación rigurosa y cercana. <em>Etimologías matemáticas</em> abre la serie «Raíces de la ciencia», que seguirá con las etimologías de la biología, la física y la química.</p>
    </div>
    <div class="acciones" style="margin-top:1.8rem"><a class="btn lleno" href="{r}contacto/">Contacto y prensa</a><a class="btn linea" href="{r}libro/">El libro</a></div>
  </div>
</div></section>
'''

SECCIONES_7 = [(1, 1, 'Apertura', 'Romper, separar y resolver'), (2, 4, '§ 7.1', 'Romper: la raíz *bhreg-'), (5, 5, '§ 7.2', 'Cribar y decidir: la raíz *krei-'),
               (6, 7, '§ 7.3', 'Separar en partes: la raíz *weidh-'), (8, 9, '§ 7.4', 'Desatar: la raíz *leu-'), (10, 11, '§ 7.5', 'Desenrollar: la rueda latina'),
               (12, 12, '§ 7.6', 'Resumen del capítulo'), (13, 13, 'Índice', 'Índice alfabético')]

def muestra(r):
    secs = ''.join(f'<li><a href="#p={a}" data-n="{a}" data-hasta="{b}"><span>{n}</span>{t}</a></li>' for a, b, n, t in SECCIONES_7)
    caps = ''.join(f'<li class="{"on" if k == 7 else ""}"><span>{k:02d}</span>' + (f'<a href="#p=1" data-n="1" data-hasta="13">{t}</a>' if k == 7 else f'<a href="{r}libro/#capitulos">{t}</a>') + '</li>' for k, t in enumerate(TEMAS, 1))
    return f'''
{cab_vista('Leer gratis · Capítulo 7', 'Romper, separar <em>y resolver</em>', 'De la raíz que significa romper salen la fracción y el fractal; de la que significa cribar, el discriminante; de la que significa desatar, la solución. El capítulo completo, tal como aparece en el libro.', 'kepler2', r)}
<section class="banda tostada lectura">
  <div class="wrap">
    <div class="lector" id="lector" data-paginas="13" data-base="{r}assets/img/muestra/" data-vista="doble">
      <aside class="lt-indice" aria-label="Índice del capítulo">
        <p class="eyebrow">En este capítulo</p>
        <ol class="lt-secs">{secs}</ol>
        <details class="lt-todos"><summary>Los 34 capítulos del libro</summary><ol>{caps}</ol></details>
        <div class="acciones lt-acc">
          <a class="btn lleno mini" href="{r}muestras/capitulo-07-romper-separar-y-resolver.pdf" download>Descargar PDF</a>
          <a class="btn linea mini" href="{r}libro/#comprar">Comprar el libro</a>
        </div>
      </aside>
      <div class="lt-principal">
        <div class="lt-barra">
          <button type="button" class="lt-prev" aria-label="Página anterior">←</button>
          <p class="lt-num" aria-live="polite">Página 1 de 13</p>
          <button type="button" class="lt-next" aria-label="Página siguiente">→</button>
          <button type="button" class="lt-vista chip">Una página</button>
        </div>
        <div class="lt-escena"></div>
        <p class="lt-ayuda">Usa las flechas del teclado o desliza el dedo para pasar página. Pulsa una página para ampliarla.</p>
        <div class="lt-minis" aria-label="Miniaturas"></div>
      </div>
    </div>
    <noscript><p class="aviso">Para hojear el capítulo hace falta JavaScript. También puedes <a href="{r}muestras/capitulo-07-romper-separar-y-resolver.pdf">descargar el PDF</a>.</p></noscript>
  </div>
</section>
<div class="lt-zoom" id="lt-zoom" hidden role="dialog" aria-modal="true" aria-label="Página ampliada"><button type="button" class="lt-cerrar" aria-label="Cerrar">×</button><img alt=""></div>
{bloque_boletin(r)}
'''

def explorador(r):
    return f'''
{cab_vista('Laboratorio · Explorador de palabras', 'De dónde viene <em>cada palabra</em>', 'Los 819 términos del libro con su etimología y su definición, y sus 86 árboles de raíces. Busca una palabra, filtra por lengua o por capítulo y sigue su familia.', 'kepler', r)}
<section class="banda explorador" id="explorador">
  <div class="wrap">
    <div class="ex-busca revela">
      <label class="ex-campo"><span class="vh">Buscar una palabra</span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
        <input id="ex-q" type="search" placeholder="Busca: fracción, parábola, frangere, «rotura»…" autocomplete="off" spellcheck="false">
      </label>
      <div class="ex-filtros">
        <div class="chips" id="ex-lenguas" role="group" aria-label="Filtrar por lengua"></div>
        <label class="ex-sel"><span class="vh">Capítulo</span><select id="ex-cap"><option value="">Todos los capítulos</option></select></label>
        <button type="button" class="btn linea mini" id="ex-azar">Palabra al azar</button>
      </div>
    </div>
    <div class="ex-cuerpo">
      <div class="ex-col"><p class="ex-cuenta" id="ex-cuenta" aria-live="polite">Cargando el léxico…</p><ul class="ex-lista" id="ex-lista"></ul></div>
      <article class="ex-ficha" id="ex-ficha" aria-live="polite"></article>
    </div>
  </div>
</section>
<section class="banda tostada">
  {ga(r, 'capitel_jonico', 'der', vel=-0.1)}
  <div class="wrap">
    <div class="cabecera-sec">
      <div><p class="eyebrow">Árboles de raíces</p><h2>Una raíz, <em>muchas ramas</em></h2></div>
      <p>Cada árbol parte de una raíz y se abre en dos ramas, normalmente la latina y la griega. Las palabras subrayadas tienen ficha en el explorador. <span class="ex-cuenta" id="ex-cuenta-r"></span></p>
    </div>
    <div class="arboles" id="ex-arboles"></div>
  </div>
</section>
'''

def contacto(r):
    return f'''
{cab_vista('Contacto y prensa', 'Hablemos', 'Prensa y radio, librerías, colegios e institutos, charlas y presentaciones.', 'ancla', r)}
<section class="banda"><div class="wrap contacto-grid">
  <div class="vias">
    <div class="via"><h3>Prensa y radio</h3><p>Entrevistas, colaboraciones y dosier de prensa con portada en alta resolución, sinopsis y biografía.</p></div>
    <div class="via"><h3>Librerías</h3><p>Presentaciones y ejemplares para la librería.</p></div>
    <div class="via"><h3>Centros educativos</h3><p>Charlas para alumnado y profesorado, y ejemplares para la biblioteca.</p></div>
    <div class="via"><h3>Correo</h3><p data-correo>Muy pronto, una dirección de correo directa.</p></div>
  </div>
  <form class="contacto" novalidate>
    <label for="c-nombre">Nombre<input id="c-nombre" name="nombre" type="text" autocomplete="name" required></label>
    <label for="c-correo">Correo<input id="c-correo" name="correo" type="email" autocomplete="email" required></label>
    <label for="c-motivo">Motivo<select id="c-motivo" name="motivo"><option>Prensa o radio</option><option>Librería</option><option>Centro educativo o charla</option><option>Otro</option></select></label>
    <label for="c-mensaje">Mensaje<textarea id="c-mensaje" name="mensaje" rows="5"></textarea></label>
    <button class="btn lleno" type="submit" style="justify-self:start">Enviar mensaje <span class="flecha">→</span></button>
    <p class="ok-claro" hidden role="status"></p>
  </form>
</div></section>
'''

def no_encontrada(r):
    return '''
<section class="banda perdido"><div class="wrap">
  <p class="eyebrow">Error 404</p>
  <p class="voz">perdido</p>
  <p style="font-family:var(--f-display);font-style:italic;font-size:1.4rem;color:var(--tinta-suave);margin-top:1rem">Del latín <span class="lat">perditus</span>: esta página no está aquí.</p>
  <div class="acciones" style="justify-content:center;margin-top:2rem"><a class="btn lleno" href="/raices-de-la-ciencia/">Volver al inicio</a></div>
</div></section>
'''

pagina('index.html', 'inicio', 'Etimologías matemáticas · Raíces de la ciencia', DESC, inicio)
pagina('libro/index.html', 'libro', 'Etimologías matemáticas', DESC, libro)
pagina('serie/index.html', 'serie', 'La serie', 'La serie «Raíces de la ciencia», de Josep Font Jiménez: las etimologías de las matemáticas, la biología, la física y la química.', serie)
pagina('palabra/index.html', 'palabra', 'Palabra de la semana', 'Cada semana, la etimología de una palabra de las matemáticas, con su figura.', palabra)
pagina('docentes/index.html', 'docentes', 'Para docentes', 'Etimologías matemáticas en el aula de secundaria y bachillerato: fichas, charlas y ejemplares para la biblioteca.', docentes)
pagina('autor/index.html', 'autor', 'El autor', 'Josep Font Jiménez, profesor de matemáticas de secundaria en Valencia y autor de la serie «Raíces de la ciencia».', autor)
pagina('muestra/index.html', 'muestra', 'Capítulo de muestra', 'Lee gratis el capítulo 7 de Etimologías matemáticas, «Romper, separar y resolver»: fracción, fractal, discriminante, disolver y más.', muestra, js='lector.js')
pagina('explorador/index.html', 'explorador', 'Explorador de palabras', 'Busca entre los 819 términos de Etimologías matemáticas: etimología, definición, raíz indoeuropea, latina, griega o árabe y familia de palabras.', explorador, js='explorador.js')
pagina('contacto/index.html', 'contacto', 'Contacto y prensa', 'Contacto para prensa y radio, librerías, centros educativos, charlas y presentaciones.', contacto)
pagina('404.html', '404', 'Página no encontrada', DESC, no_encontrada)
print('ok')

# Mapa del sitio y robots
with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in PAGINAS_MAPA:
        f.write(f'  <url><loc>{u}</loc></url>\n')
    f.write('</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
    f.write('User-agent: *\nAllow: /\n\nSitemap: ' + SITE + 'sitemap.xml\n')
print('ok')
