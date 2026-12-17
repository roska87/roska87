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

# Mismos colores que roska87.github.io (estilo.css).
TEMAS = {
    'light': dict(fondo='#ffffff', borde='#e6ddd5', texto='#1d1b19', suave='#5f5f64', acento='#a84d17',
                  acento_texto='#ffffff', calido='#f3e2d3', calido_op='1'),
    'dark':  dict(fondo='#1f1b17', borde='#2f2924', texto='#f5f1ec', suave='#a1a1a6', acento='#f08a4b',
                  acento_texto='#1a0f08', calido='#d9773f', calido_op='.18'),
}

W, PAD, ICONO = 280, 20, 60
FUENTE = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"


def icono_b64(nombre):
    im = Image.open(os.path.join(SITIO, nombre + '.png')).convert('RGB').resize((120, 120), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def lineas(desc):
    return textwrap.wrap(desc, 34)


ALTO = PAD + ICONO + 18 + max(len(lineas(a[3])) for a in APPS) * 20 + 52


def tarjeta(clave, nombre, plataformas, desc, t):
    y_desc = PAD + ICONO + 24
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{ALTO}" viewBox="0 0 {W} {ALTO}" role="img" aria-label="{escape(nombre)}: {escape(desc)}">',
        f'<defs><clipPath id="c"><rect x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" rx="14"/></clipPath></defs>',
        f'<rect x="0.5" y="0.5" width="{W-1}" height="{ALTO-1}" rx="20" fill="{t["fondo"]}" stroke="{t["borde"]}"/>',
        f'<image x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" clip-path="url(#c)" href="data:image/png;base64,{icono_b64(clave)}"/>',
        f'<rect x="{PAD}" y="{PAD}" width="{ICONO}" height="{ICONO}" rx="14" fill="none" stroke="{t["borde"]}"/>',
        f'<g font-family="{FUENTE}">',
        f'<text x="{PAD+ICONO+16}" y="{PAD+22}" font-size="19" font-weight="600" fill="{t["texto"]}">{escape(nombre)}</text>',
    ]
    for i, p in enumerate(plataformas):
        partes.append(f'<text x="{PAD+ICONO+16}" y="{PAD+42+i*16}" font-size="12" fill="{t["suave"]}">{escape(p)}</text>')
    for i, l in enumerate(lineas(desc)):
        partes.append(f'<text x="{PAD}" y="{y_desc+i*20}" font-size="14" fill="{t["texto"]}">{escape(l)}</text>')
    partes.append(f'<rect x="{PAD}" y="{ALTO-PAD-32}" width="112" height="32" rx="16" fill="{t["acento"]}"/>')
    partes.append(f'<text x="{PAD+56}" y="{ALTO-PAD-11}" text-anchor="middle" font-size="13.5" font-weight="600" fill="{t["acento_texto"]}">App Store ↗</text>')
    partes.append('</g></svg>')
    return '\n'.join(partes)


def encabezado(t):
    HW, HH = 840, 330
    with open(os.path.join(SITIO, 'ari.jpg'), 'rb') as f:
        foto = base64.b64encode(f.read()).decode()
    cx, cy, r = HW // 2, 112, 70
    return '\n'.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{HW}" height="{HH}" viewBox="0 0 {HW} {HH}" role="img" aria-label="Hi, I\'m Ari. I make software, and not only software. Most of it works.">',
        '<defs>',
        f'<radialGradient id="g" cx=".5" cy=".45" r=".5"><stop offset="0" stop-color="{t["calido"]}" stop-opacity="{t["calido_op"]}"/><stop offset=".55" stop-color="{t["calido"]}" stop-opacity="{float(t["calido_op"])*.55:.2f}"/><stop offset="1" stop-color="{t["calido"]}" stop-opacity="0"/></radialGradient>',
        f'<clipPath id="a"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>',
        '</defs>',
        f'<rect width="{HW}" height="{HH}" rx="24" fill="url(#g)"/>',
        f'<circle cx="{cx}" cy="{cy}" r="{r+7}" fill="none" stroke="{t["borde"]}" stroke-width="1.5"/>',
        f'<image x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" clip-path="url(#a)" href="data:image/jpeg;base64,{foto}"/>',
        f'<g font-family="{FUENTE}" text-anchor="middle">',
        f'<text x="{cx}" y="{cy+r+48}" font-size="27" font-weight="700" fill="{t["texto"]}">Hi, I\'m Ari 👋</text>',
        f'<text x="{cx}" y="{cy+r+82}" font-size="17" fill="{t["suave"]}">I make software, and not only software. Most of it works.</text>',
        f'<text x="{cx}" y="{cy+r+108}" font-size="13.5" font-style="italic" fill="{t["suave"]}">Hago software, y no solo software. La mayoría funciona.</text>',
        '</g></svg>'])


os.makedirs(os.path.join(RAIZ, 'assets'), exist_ok=True)
for tema, t in TEMAS.items():
    with open(os.path.join(RAIZ, 'assets', f'encabezado-{tema}.svg'), 'w') as f:
        f.write(encabezado(t))
for clave, nombre, plat, desc in APPS:
    for tema, t in TEMAS.items():
        with open(os.path.join(RAIZ, 'assets', f'{clave}-{tema}.svg'), 'w') as f:
            f.write(tarjeta(clave, nombre, plat, desc, t))
print('alto', ALTO)
