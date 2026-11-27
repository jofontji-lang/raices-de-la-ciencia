"""Grabados y figuras originales de la web, generados como SVG.

Todo lo que hay aquí está dibujado a partir de fórmulas: no hay imágenes de terceros.
Los trazos con class="dibuja" se dibujan solos al aparecer en pantalla (ver web.js).
"""
import math

ORO = '#D9C59B'


def _pts(ps):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)


def _path(ps):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in ps)


# ------------------------------------------------------------------ curvas con nombre
def _curvas():
    """Devuelve [(nombre, origen, lista de puntos en una celda 300x220 centrada en 150,110)]."""
    c = []
    # Espiral de Arquímedes  r = a·θ
    ps = []
    for i in range(0, 721):
        t = i / 720 * 6 * math.pi; r = 5.2 * t
        ps.append((150 + r * math.cos(t), 110 - r * math.sin(t)))
    c.append(('espiral', 'gr. σπεῖρα, ‘enroscadura’', ps))
    # Cicloide
    ps = []; R = 22
    for i in range(0, 401):
        t = i / 400 * 4 * math.pi
        ps.append((150 - 2 * math.pi * R + R * (t - math.sin(t)), 150 - R * (1 - math.cos(t))))
    c.append(('cicloide', 'gr. κυκλοειδής, ‘con forma de círculo’', ps))
    # Lemniscata de Bernoulli
    ps = []; a = 105
    for i in range(0, 401):
        t = i / 400 * 2 * math.pi; d = 1 + math.sin(t) ** 2
        ps.append((150 + a * math.cos(t) / d, 110 + a * math.sin(t) * math.cos(t) / d))
    c.append(('lemniscata', 'lat. lemniscatus, ‘adornado con cintas’', ps))
    # Cardioide
    ps = []; a = 44
    for i in range(0, 401):
        t = i / 400 * 2 * math.pi; r = a * (1 - math.cos(t))
        ps.append((185 + r * math.cos(t) - 0, 110 + r * math.sin(t)))
    c.append(('cardioide', 'gr. καρδία, ‘corazón’', ps))
    # Catenaria
    ps = []; a = 34
    for i in range(0, 201):
        x = -110 + 220 * i / 200
        ps.append((150 + x, 190 - a * (math.cosh(x / a / 1.6) - 1) * 1.15 + 0 - 0))
    ps = [(x, y - 0) for x, y in ps]
    c.append(('catenaria', 'lat. catena, ‘cadena’', ps))
    # Rosa de cuatro pétalos
    ps = []
    for i in range(0, 801):
        t = i / 800 * 2 * math.pi; r = 92 * math.cos(2 * t)
        ps.append((150 + r * math.cos(t), 110 + r * math.sin(t)))
    c.append(('rosa', 'lat. rosa, por sus pétalos', ps))
    # Parábola
    ps = []
    for i in range(0, 201):
        x = -85 + 170 * i / 200
        ps.append((150 + x, 195 - x * x / 46))
    c.append(('parábola', 'gr. παραβολή, ‘comparación’', ps))
    # Hipérbola (dos ramas, solo una para el trazo)
    ps = []
    for sg in (1, -1):
        rama = [(150 + sg * 30 * math.cosh(t), 110 + 30 * math.sinh(t)) for t in [-1.75 + 3.5 * i / 200 for i in range(201)]]
        ps.append(rama)
    c.append(('hipérbola', 'gr. ὑπερβολή, ‘exceso’', ps))
    return c


def panorama_curvas(color=ORO, etiquetas='#FBF6EC'):
    """Tira panorámica de curvas con nombre, para fondos a sangre."""
    cur = _curvas(); W = 300; out = []
    for i, (n, o, ps) in enumerate(cur):
        dx = i * W
        ramas = ps if isinstance(ps[0], list) else [ps]
        p = ' '.join(_path([(x + dx, y) for x, y in r]) for r in ramas)
        out.append(f'<path class="dibuja" d="{p}" fill="none" stroke="{color}" stroke-width="1.3"/>')
        out.append(f'<text x="{dx+150}" y="252" text-anchor="middle" fill="{etiquetas}" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="22">{n}</text>')
        out.append(f'<text x="{dx+150}" y="276" text-anchor="middle" fill="{color}" opacity=".8" font-family="Jost, sans-serif" font-size="9.5" font-style="italic">{o}</text>')
        if i:
            out.append(f'<line x1="{dx}" y1="30" x2="{dx}" y2="270" stroke="{color}" stroke-width=".5" opacity=".35"/>')
    ejes = f'<line x1="0" y1="10" x2="{W*len(cur)}" y2="10" stroke="{color}" stroke-width=".6" opacity=".5"/><line x1="0" y1="296" x2="{W*len(cur)}" y2="296" stroke="{color}" stroke-width=".6" opacity=".5"/>'
    return f'<svg viewBox="0 0 {W*len(cur)} 306" preserveAspectRatio="xMidYMid meet" aria-hidden="true">{ejes}{"".join(out)}</svg>'


# ------------------------------------------------------------------ Pitágoras
def pitagoras(trazo='currentColor', s='p'):
    # triángulo rectángulo 3-4-5 con cuadrados sobre los lados
    k = 26
    A = (200, 330); B = (200 + 4 * k, 330); Cc = (200, 330 - 3 * k)
    def sq(P, Q, out=1):
        dx, dy = Q[0] - P[0], Q[1] - P[1]
        nx, ny = dy * out, -dx * out
        return [P, Q, (Q[0] + nx, Q[1] + ny), (P[0] + nx, P[1] + ny)]
    s1 = sq(A, B, -1); s2 = sq(Cc, A, -1); s3 = sq(B, Cc, -1)
    hat = f'<pattern id="pt{s}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><line x1="0" y1="0" x2="0" y2="5" stroke="{trazo}" stroke-width=".5"/></pattern>'
    return f'''<svg viewBox="40 60 520 400" aria-hidden="true"><defs>{hat}</defs>
<g fill="none" stroke="{trazo}" stroke-linejoin="round">
<polygon class="dibuja" points="{_pts(s1)}" stroke-width="1.1"/>
<polygon class="dibuja" points="{_pts(s2)}" stroke-width="1.1"/>
<polygon class="dibuja" points="{_pts(s3)}" stroke-width="1.4" fill="url(#pt{s})"/>
<polygon class="dibuja" points="{_pts([A,B,Cc])}" stroke-width="2"/>
<path d="M{A[0]} {A[1]-12} h12 v12" stroke-width="1"/>
</g>
<g fill="{trazo}" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="20" text-anchor="middle">
<text x="{(B[0]+Cc[0])/2+118}" y="{(B[1]+Cc[1])/2+8}" text-anchor="start">hipotenusa</text>
<text x="{(A[0]+B[0])/2}" y="{A[1]+70}">cateto</text>
<text x="{A[0]-46}" y="{(A[1]+Cc[1])/2+6}">cateto</text>
</g></svg>'''


# ------------------------------------------------------------------ Euclides I.1
def euclides(trazo='currentColor'):
    A = (170, 230); B = (290, 230); r = 120
    C = (230, 230 - r * math.sqrt(3) / 2)
    return f'''<svg viewBox="20 60 420 300" aria-hidden="true"><g fill="none" stroke="{trazo}">
<circle class="dibuja" cx="{A[0]}" cy="{A[1]}" r="{r}" stroke-width="1"/>
<circle class="dibuja" cx="{B[0]}" cy="{B[1]}" r="{r}" stroke-width="1"/>
<line x1="30" y1="230" x2="430" y2="230" stroke-width=".6" stroke-dasharray="3 4"/>
<polygon class="dibuja" points="{_pts([A,B,C])}" stroke-width="2"/>
</g><g fill="{trazo}" font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="20">
<circle cx="{A[0]}" cy="{A[1]}" r="3"/><circle cx="{B[0]}" cy="{B[1]}" r="3"/><circle cx="{C[0]:.1f}" cy="{C[1]:.1f}" r="3"/>
<text x="{A[0]-22}" y="{A[1]+24}">A</text><text x="{B[0]+10}" y="{B[1]+24}">B</text><text x="{C[0]-6:.1f}" y="{C[1]-12:.1f}">Γ</text>
</g></svg>'''


# ------------------------------------------------------------------ compás
def compas(trazo='currentColor'):
    return f'''<svg viewBox="0 0 300 400" aria-hidden="true"><g fill="none" stroke="{trazo}" stroke-linecap="round" stroke-linejoin="round">
<circle cx="150" cy="40" r="14" stroke-width="1.6"/><path d="M150 26 V8" stroke-width="2"/>
<path class="dibuja" d="M142 52 L70 360 M158 52 L230 360" stroke-width="5"/>
<path d="M70 360 l-3 18 M230 360 l2 14" stroke-width="2"/>
<path d="M104 210 Q150 196 196 210" stroke-width="1.4"/>
<path class="dibuja" d="M40 380 A190 190 0 0 1 262 380" stroke-width="1" stroke-dasharray="4 5"/>
</g></svg>'''


# ------------------------------------------------------------------ letras griegas
def alfabeto(color='currentColor'):
    letras = 'α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ τ υ φ χ ψ ω'.split()
    filas = []
    for f in range(3):
        fila = ' '.join(letras[(f * 8 + i) % 24] for i in range(16))
        filas.append(f'<text x="0" y="{120 + f*150}" font-family="GFS Didot, serif" font-size="120" letter-spacing="40" fill="{color}">{fila}</text>')
    return f'<svg viewBox="0 0 2400 470" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{"".join(filas)}</svg>'


# ------------------------------------------------------------------ evolución de las cifras
def cifras(color='currentColor'):
    """Panorámica de cifras: romanas, arábigo-orientales y actuales (tipográficas, sin imágenes)."""
    filas = [('I II III IV V VI VII VIII IX X', 'Cormorant Garamond, serif', 64),
             ('١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩ ٠', 'serif', 64),
             ('1 2 3 4 5 6 7 8 9 0', 'Cormorant Garamond, serif', 64)]
    t = ''.join(f'<text x="600" y="{90 + i*110}" text-anchor="middle" font-family="{f}" font-size="{s}" letter-spacing="18" fill="{color}">{txt}</text>' for i, (txt, f, s) in enumerate(filas))
    return f'<svg viewBox="0 0 1200 360" aria-hidden="true">{t}</svg>'
