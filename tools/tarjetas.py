"""Genera las tarjetas SVG de las apps (claro y oscuro) para el README de perfil.

Uso: python3 tools/tarjetas.py   (desde la raíz del repo)
Los íconos se leen de ../roska87.github.io/img/ y van incrustados en el SVG,
porque GitHub no deja que un SVG cargue imágenes externas.
"""
import base64, io, os, textwrap
from xml.sax.saxutils import escape
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITIO = os.path.join(RAIZ, '..', 'roska87.github.io', 'img')

APPS = [
    ('runwave', 'Runwave', ['iPhone · iPad · Apple Watch', 'Android coming soon'],
     'Structured running workouts, from your phone to your watch.'),
    ('crisol', 'Crisol', ['iPhone'],
     "Personal finances: what you have today, what's on your cards, and what's coming."),
    ('incide', 'Incide', ['iPhone'],
     'A crowd-sourced map of incidents, made by people.'),
]

TEMAS = {
    'light': dict(fondo='#f6f8fa', borde='#d0d7de', texto='#1f2328', suave='#59636e', acento='#0969da'),
    'dark':  dict(fondo='#151b23', borde='#3d444d', texto='#f0f6fc', suave='#9198a1', acento='#4493f8'),
}

W, PAD, ICONO = 280, 20, 60
FUENTE = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def icono_b64(nombre):
    im = Image.open(os.path.join(SITIO, nombre + '.png')).convert('RGB').resize((120, 120), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def lineas(desc):
    return textwrap.wrap(desc, 34)


ALTO = PAD + ICONO + 18 + max(len(lineas(a[3])) for a in APPS) * 20 + 34


def tarjeta(clave, nombre, plataformas, desc, t):
    y_desc = PAD + ICONO + 24
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{ALTO}" viewBox="0 0 {W} {ALTO}" role="img" aria-label="{escape(nombre)}: {escape(desc)}">',
        f'<defs><clipPath id="c"><rect x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" rx="14"/></clipPath></defs>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{ALTO-1}" rx="16" fill="{t["fondo"]}" stroke="{t["borde"]}"/>',
        f'<image x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" clip-path="url(#c)" href="data:image/png;base64,{icono_b64(clave)}"/>',
        f'<rect x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" rx="14" fill="none" stroke="{t["borde"]}"/>',
        f'<g font-family="{FUENTE}">',
        f'<text x="{PAD+ICONO+16}" y="{PAD+22}" font-size="19" font-weight="600" fill="{t["texto"]}">{escape(nombre)}</text>',
    ]
    for i, p in enumerate(plataformas):
        partes.append(f'<text x="{PAD+ICONO+16}" y="{PAD+42+i*16}" font-size="12" fill="{t["suave"]}">{escape(p)}</text>')
    for i, l in enumerate(lineas(desc)):
        partes.append(f'<text x="{PAD}" y="{y_desc+i*20}" font-size="14" fill="{t["texto"]}">{escape(l)}</text>')
    partes.append(f'<text x="{PAD}" y="{ALTO-PAD}" font-size="13" font-weight="600" fill="{t["acento"]}">App Store ↗</text>')
    partes.append('</g></svg>')
    return '\n'.join(partes)


os.makedirs(os.path.join(RAIZ, 'assets'), exist_ok=True)
for clave, nombre, plat, desc in APPS:
    for tema, t in TEMAS.items():
        with open(os.path.join(RAIZ, 'assets', f'{clave}-{tema}.svg'), 'w') as f:
            f.write(tarjeta(clave, nombre, plat, desc, t))
print('alto', ALTO)
