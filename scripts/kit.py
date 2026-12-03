"""Shared palette, fonts and SVG helpers for the profile art."""
import base64, io, os
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, 'assets')

CREAM, INK, PAPER = '#E8E5DD', '#0C0C0C', '#F4F2EC'
PINK, HOT, YELLOW, ORANGE = '#FF4BB9', '#FF009D', '#FFFF5F', '#FF6100'
TEAL, GREEN, LBLUE, LINE = '#00E6C3', '#90CD26', '#B3D3FF', '#9BD3EE'

FONTS = {'sans': 'Outfit.ttf', 'mono': 'JetBrainsMono.ttf'}


@lru_cache(None)
def _static(kind, weight):
    f = TTFont(os.path.join(HERE, 'fonts', FONTS[kind]))
    return instancer.instantiateVariableFont(f, {'wght': weight}, inplace=False)


def width(text, size, kind='sans', weight=400):
    f = _static(kind, weight)
    cmap, hmtx, upm = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[ord('?')])][0] for c in text) * size / upm


def face(family, kind, weight, text):
    """@font-face rule with a subset of the font holding only the glyphs this SVG draws."""
    f = TTFont(io.BytesIO(_bytes(kind, weight)))
    opts = subset.Options(); opts.flavor = 'woff'; opts.layout_features = ['kern', 'liga']; opts.name_IDs = []
    s = subset.Subsetter(opts); s.populate(text=''.join(sorted(set(text + ' ')))); s.subset(f)
    buf = io.BytesIO(); f.flavor = 'woff'; f.save(buf)
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff;base64,{base64.b64encode(buf.getvalue()).decode()}) format('woff')}}"


@lru_cache(None)
def _bytes(kind, weight):
    buf = io.BytesIO(); _static(kind, weight).save(buf); return buf.getvalue()


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def wrap(text, size, maxw, kind='sans', weight=400):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if width(t, size, kind, weight) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur] if cur else lines


def svg(w, h, body, fonts=(), css='', title='', rx=0):
    """fonts: list of (family, kind, weight, text_used)"""
    style = ''.join(face(*f) for f in fonts) + css
    t = f'<title>{esc(title)}</title>' if title else ''
    if rx: body = f'<clipPath id="round"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#round)">{body}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">{t}'
            f'<style>{style}</style>{body}</svg>')


def write(name, content):
    os.makedirs(os.path.dirname(os.path.join(ASSETS, name)), exist_ok=True)
    with open(os.path.join(ASSETS, name), 'w') as fh: fh.write(content)
    return f'assets/{name}'
