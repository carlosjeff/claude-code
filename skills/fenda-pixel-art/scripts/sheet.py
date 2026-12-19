"""Prancha de comparação. Uso:
    python3 sheet.py out.png --ours a.png b.png ... --ref redstone glowstone_dust [--jar caminho.jar]

Linha 1: nossas texturas em 8x sobre slot de inventário. Linha 2: referências vanilla em 8x.
Embaixo: todas em 1x e 2x, sobre o cinza do inventário e sobre fundo escuro (como no jogo).
As referências vêm direto do jar do cliente (só para olhar; não copiar pixels).
"""
import glob
import io
import os
import sys
import zipfile
from PIL import Image, ImageDraw, ImageFont

SLOT, SLOT_D, SLOT_L, INV, DARK = (139, 139, 139), (55, 55, 55), (255, 255, 255), (198, 198, 198), (40, 40, 44)


def find_jar():
    hits = sorted(glob.glob(os.path.expanduser('~/.gradle/caches/neoformruntime/artifacts/minecraft_*_client.jar')))
    return hits[-1] if hits else None


def vanilla(jar, name):
    with zipfile.ZipFile(jar) as z:
        for kind in ('item', 'block'):
            p = f'assets/minecraft/textures/{kind}/{name}.png'
            if p in z.namelist():
                im = Image.open(io.BytesIO(z.read(p))).convert('RGBA')
                return im.crop((0, 0, 16, 16))
    raise SystemExit(f'não achei {name} no jar')


def slot(im, k):
    s = 16 * k + 2 * k
    c = Image.new('RGBA', (s, s), SLOT + (255,))
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, s - 1, k - 1], fill=SLOT_D)
    d.rectangle([0, 0, k - 1, s - 1], fill=SLOT_D)
    d.rectangle([0, s - k, s - 1, s - 1], fill=SLOT_L)
    d.rectangle([s - k, 0, s - 1, s - 1], fill=SLOT_L)
    c.alpha_composite(im.resize((16 * k, 16 * k), Image.NEAREST), (k, k))
    return c


def main(argv):
    out = argv[0]
    ours, refs, jar, mode = [], [], None, None
    for a in argv[1:]:
        if a in ('--ours', '--ref', '--jar'):
            mode = a
        elif mode == '--ours':
            ours.append((os.path.splitext(os.path.basename(a))[0], Image.open(a).convert('RGBA')))
        elif mode == '--ref':
            refs.append(a)
        elif mode == '--jar':
            jar = a
    jar = jar or find_jar()
    refs = [(n, vanilla(jar, n)) for n in refs] if refs and jar else []
    k, gap, lab = 8, 12, 14
    cell = 16 * k + 2 * k
    rows = [r for r in (ours, refs) if r]
    ncol = max(len(r) for r in rows)
    strip_items = ours + refs
    sw = len(strip_items) * (16 + 2 * 16 + 12) + gap * 2
    W = max(ncol * (cell + gap) + gap, sw)
    H = gap + len(rows) * (cell + lab + gap) + 2 * (32 + gap) + gap
    img = Image.new('RGBA', (W, H), (60, 60, 66, 255))
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    y = gap
    for r in rows:
        x = gap
        for name, im in r:
            img.alpha_composite(slot(im, k), (x, y))
            d.text((x, y + cell + 1), name, fill=(230, 230, 230), font=font)
            x += cell + gap
        y += cell + lab + gap
    for bg in (INV, DARK):
        d.rectangle([0, y, W, y + 32 + gap], fill=bg)
        x = gap
        for _, im in strip_items:
            img.alpha_composite(im, (x, y + 8))
            img.alpha_composite(im.resize((32, 32), Image.NEAREST), (x + 20, y + 0))
            x += 16 + 2 * 16 + 12
        y += 32 + gap
    img.save(out)
    print(out)


if __name__ == '__main__':
    main(sys.argv[1:])
