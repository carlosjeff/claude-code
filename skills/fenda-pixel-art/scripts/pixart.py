"""Pixel art em grade: paleta com rampas (mudança de matiz) e desenho por strings de 16 caracteres.

    pal = {'A': '#1d1f33', 'B': '#34384f', ...}       # letra -> cor ('.' = transparente)
    img = draw(['................', ...], pal)          # 16 strings de 16
    img = over(img, rows_detalhe, {'x': '#ffffff'})   # sobrepõe só onde a letra está na paleta
"""
import colorsys
from PIL import Image


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexc(c):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in c)


def _toward(h, target, amount):
    """Gira o matiz h (0-360) até `amount` graus na direção mais curta de `target`."""
    d = (target - h + 180) % 360 - 180
    return (h + max(-amount, min(amount, d))) % 360


def ramp(base, n=6, hue_shift=18, light=(0.10, 0.88), sat_boost=0.15):
    """Rampa escuro -> claro a partir de `base`. Claros puxam para amarelo (60°), escuros para azul (240°)."""
    r, g, b = (v / 255 for v in rgb(base))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    h *= 360
    out = []
    for i in range(n):
        t = i / (n - 1)
        hh = _toward(h, 60, hue_shift * (t - 0.5) * 2) if t > 0.5 else _toward(h, 240, hue_shift * (0.5 - t) * 2)
        ll = light[0] + (light[1] - light[0]) * t
        ss = max(0.0, min(1.0, s * (1 + sat_boost * (1 - abs(t - 0.5) * 2)) - 0.15 * abs(t - 0.5) * 2 * s))
        out.append(hexc(tuple(v * 255 for v in colorsys.hls_to_rgb(hh / 360, ll, ss))))
    return out


def draw(rows, pal, size=16):
    assert len(rows) == size, f'{len(rows)} linhas, esperado {size}'
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    return over(img, rows, pal)


def over(img, rows, pal):
    w, h = img.size
    for y, row in enumerate(rows):
        assert len(row) == w, f'linha {y} tem {len(row)} colunas: {row!r}'
        for x, ch in enumerate(row):
            if ch in pal and pal[ch] is not None:
                img.putpixel((x, y), rgb(pal[ch]) + (255,))
    return img


def big(img, k=8):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)
