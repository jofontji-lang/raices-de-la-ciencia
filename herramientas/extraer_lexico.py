#!/usr/bin/env python3
"""Extrae el léxico del libro para el explorador de etimologías.

Lee los capítulos LaTeX del repositorio del libro (etimolog-as) y escribe
assets/datos/lexico.json con:
  - términos: cada \\defitem (término, etimología, definición, capítulo)
  - raíces:   cada \\raiz (raíz, significado, ramas y palabras, capítulo)
No inventa nada: todo sale literalmente del texto del libro.

Uso:  python3 herramientas/extraer_lexico.py RUTA/AL/REPO/etimolog-as
"""
import json, os, re, sys, unicodedata

LIBRO = sys.argv[1] if len(sys.argv) > 1 else '../etimolog-as'
AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, '..', 'assets', 'datos', 'lexico.json')

# ---------------------------------------------------------------- lectura de argumentos
def args(s, i, n, opcionales=0):
    """Lee n argumentos {..} (y hasta `opcionales` [..]) desde la posición i."""
    out = []
    for _ in range(opcionales):
        while i < len(s) and s[i] in ' \n\t': i += 1
        if i < len(s) and s[i] == '[':
            j = s.index(']', i); i = j + 1
    for _ in range(n):
        while i < len(s) and s[i] in ' \n\t%': i += 1
        if i >= len(s) or s[i] != '{': return None, i
        prof = 0; j = i
        while j < len(s):
            c = s[j]
            if c == '\\': j += 2; continue
            if c == '{': prof += 1
            elif c == '}':
                prof -= 1
                if prof == 0: break
            j += 1
        out.append(s[i + 1:j]); i = j + 1
    return out, i

def buscar(s, macro, n, opcionales=0):
    for m in re.finditer(r'\\' + macro + r'(?![a-zA-Z])', s):
        a, _ = args(s, m.end(), n, opcionales)
        if a: yield m.start(), a

# ---------------------------------------------------------------- LaTeX -> HTML sencillo
SIMB = {r'\cdot': '·', r'\times': '×', r'\ldots': '…', r'\cdots': '⋯', r'\dots': '…', r'\pi': 'π', r'\alpha': 'α',
        r'\beta': 'β', r'\gamma': 'γ', r'\delta': 'δ', r'\Delta': 'Δ', r'\theta': 'θ', r'\omega': 'ω', r'\Omega': 'Ω',
        r'\lambda': 'λ', r'\mu': 'μ', r'\sigma': 'σ', r'\Sigma': 'Σ', r'\varphi': 'φ', r'\phi': 'φ', r'\epsilon': 'ε',
        r'\varepsilon': 'ε', r'\rho': 'ρ', r'\tau': 'τ', r'\infty': '∞', r'\to': '→', r'\rightarrow': '→',
        r'\Rightarrow': '⇒', r'\Leftrightarrow': '⇔', r'\iff': '⇔', r'\leq': '≤', r'\le': '≤', r'\geq': '≥', r'\ge': '≥',
        r'\neq': '≠', r'\ne': '≠', r'\approx': '≈', r'\equiv': '≡', r'\in': '∈', r'\notin': '∉', r'\subset': '⊂',
        r'\subseteq': '⊆', r'\cup': '∪', r'\cap': '∩', r'\emptyset': '∅', r'\varnothing': '∅', r'\forall': '∀',
        r'\exists': '∃', r'\neg': '¬', r'\wedge': '∧', r'\vee': '∨', r'\pm': '±', r'\circ': '∘', r'\sum': '∑',
        r'\prod': '∏', r'\int': '∫', r'\oint': '∮', r'\iint': '∬', r'\partial': '∂', r'\nabla': '∇', r'\perp': '⊥', r'\parallel': '∥',
        r'\angle': '∠', r'\sim': '∼', r'\cong': '≅', r'\mid': '|', r'\quad': ' ', r'\qquad': '  ', r'\,': ' ',
        r'\;': ' ', r'\!': '', r'\colon': ':', r'\lvert': '|', r'\rvert': '|', r'\|': '‖', r'\{': '{', r'\}': '}',
        r'\langle': '⟨', r'\rangle': '⟩', r'\setminus': '∖', r'\mapsto': '↦', r'\times': '×', r'\div': '÷',
        r'\sin': 'sen', r'\cos': 'cos', r'\tan': 'tan', r'\log': 'log', r'\ln': 'ln', r'\lim': 'lim', r'\max': 'máx',
        r'\min': 'mín', r'\det': 'det', r'\exp': 'exp', r'\sen': 'sen', r'\left': '', r'\right': '', r'\displaystyle': ''}
BB = {'N': 'ℕ', 'Z': 'ℤ', 'Q': 'ℚ', 'R': 'ℝ', 'C': 'ℂ'}

def mates(t):
    t = t.replace('\\ ', ' ')
    t = re.sub(r'\\mathbb\{(\w)\}', lambda m: BB.get(m.group(1), m.group(1)), t)
    t = re.sub(r'\\[dt]?frac(\w)(\w)', r'\1/\2', t)
    t = re.sub(r'\\[dt]?frac\{([^{}]*)\}(\w)', r'(\1)/\2', t)
    for _ in range(4):
        t = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', r'(\1)/(\2)', t)
        t = re.sub(r'\\sqrt\{([^{}]*)\}', r'√(\1)', t)
        t = re.sub(r'\\(?:vec|overrightarrow)\{([^{}]*)\}', r'\1⃗', t)
        t = re.sub(r'\\(?:overline|bar)\{([^{}]*)\}', r'\1̅', t)
        t = re.sub(r'\\(?:hat|widehat)\{([^{}]*)\}', r'\1̂', t)
        t = re.sub(r'\\(?:text|mathrm|operatorname|mathit|mathbf|textrm)\{([^{}]*)\}', r'\1', t)
        t = re.sub(r'\^\{([^{}]*)\}', r'<sup>\1</sup>', t)
        t = re.sub(r'_\{([^{}]*)\}', r'<sub>\1</sub>', t)
    t = re.sub(r'\^(\\?\w)', r'<sup>\1</sup>', t)
    t = re.sub(r'_(\\?\w)', r'<sub>\1</sub>', t)
    for k in sorted(SIMB, key=len, reverse=True):
        t = re.sub(re.escape(k) + (r'(?![a-zA-Z])' if k[-1].isalpha() else ''), SIMB[k].replace('{', '\x01').replace('}', '\x02'), t)
    t = re.sub(r'\(([A-Za-z0-9α-ω])\)/\(([A-Za-z0-9α-ω])\)', r'\1/\2', t)
    t = re.sub(r'\\[a-zA-Z]+', '', t).replace('{', '').replace('}', '')
    return '<span class="m">' + t.strip() + '</span>'

def html(t):
    t = re.sub(r'(?<!\\)%.*', '', t)
    t = re.sub(r'\\(?:begin|end)\{[^{}]*\}', ' ', t)
    t = t.replace('\\,', '\u202f')
    t = re.sub(r'\$([^$]+)\$', lambda m: mates(m.group(1)), t)
    t = re.sub(r'\\\((.+?)\\\)', lambda m: mates(m.group(1)), t)
    for _ in range(4):
        t = re.sub(r'\\(?:emph|textit|itshape)\{([^{}]*)\}', r'<i>\1</i>', t)
        t = re.sub(r'\\textbf\{([^{}]*)\}', r'<b>\1</b>', t)
        t = re.sub(r'\\textsc\{([^{}]*)\}', r'<span class="vs">\1</span>', t)
        t = re.sub(r'\\lng\{([^{}]*)\}', r'<span class="lng">\1</span> ', t)
        t = re.sub(r'\\(?:term|apoyo|defmat|textrm|mbox|text|griego|gr)\{([^{}]*)\}', r'\1', t)
        t = re.sub(r'\\termi\{([^{}]*)\}\{([^{}]*)\}', r'\1', t)
        t = re.sub(r'\\(?:index|label|ref|cite|footnote)\{[^{}]*\}', '', t)
    t = t.replace('\\\\', ' ').replace('~', ' ').replace('--', '–').replace("``", '“').replace("''", '”')
    t = t.replace('\\&', '&amp;').replace('\\%', '%').replace('\\_', '_').replace('\\#', '#')
    t = re.sub(r'\\[a-zA-Z]+\*?', '', t)
    t = t.replace('{', '').replace('}', '').replace('\x01', '{').replace('\x02', '}')
    return re.sub(r'\s+', ' ', t).strip()

def plano(t):
    return re.sub(r'<[^>]+>', '', html(t))

def clave(t):
    t = unicodedata.normalize('NFD', plano(t).lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn')

# ---------------------------------------------------------------- recorrido
temas = {}
for m in re.finditer(r'\\definetema\{(\d+)\}\{([^}]*)\}', open(os.path.join(LIBRO, 'temas.tex'), encoding='utf-8').read()):
    temas[int(m.group(1))] = m.group(2)

terminos, raices = [], []
cap_dir = os.path.join(LIBRO, 'capitulos')
for f in sorted(os.listdir(cap_dir)):
    m = re.match(r'cap(\d+)-', f)
    if not m: continue
    n = int(m.group(1))
    s = open(os.path.join(cap_dir, f), encoding='utf-8').read()
    s = re.sub(r'(?<!\\)%[^\n]*', '', s)
    for _, (t, e, d) in buscar(s, 'defitem', 3):
        terminos.append({'t': plano(t), 'e': html(e), 'd': html(d), 'c': n, 'k': clave(t)})
    for _, a in buscar(s, 'raiz', 6, opcionales=2):
        raiz, sig, r1, p1, r2, p2 = a
        ramas = []
        for etiqueta, pal in ((r1, p1), (r2, p2)):
            ps = [plano(x) for x in re.split(r',|\\\\', pal) if plano(x)]
            if ps or plano(etiqueta): ramas.append({'r': html(etiqueta), 'p': ps})
        raices.append({'r': plano(raiz), 's': plano(sig), 'ramas': ramas, 'c': n})

datos = {'capitulos': {str(k): v for k, v in sorted(temas.items())}, 'terminos': terminos, 'raices': raices}
os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
json.dump(datos, open(SALIDA, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(terminos), 'términos ·', len(raices), 'raíces ·', os.path.getsize(SALIDA) // 1024, 'KB')
