"""Checagem de textura 16x16 de item no estilo Minecraft. Uso: python3 check.py a.png b.png ... [--family]

Cada item ganha nota 0-100. GRAVE tira 15, aviso tira 5. --family compara a cor média dos itens entre si
(irmãos que se confundem em 1x).
"""
import sys
from PIL import Image


def lum(c):
    r, g, b = c[:3]
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def check(path):
    im = Image.open(path).convert('RGBA')
    w, h = im.size
    px = im.load()
    probs = []
    if (w, h) != (16, 16):
        probs.append(('GRAVE', f'tamanho {w}x{h}, esperado 16x16'))
    op = {(x, y) for y in range(h) for x in range(w) if px[x, y][3] > 0}
    if not op:
        return 0, [('GRAVE', 'vazia')], None
    semi = [p for p in op if px[p][3] < 255]
    if semi:
        probs.append(('GRAVE', f'{len(semi)} pixels semitransparentes (alfa tem que ser 0 ou 255)'))
    edge_ring = [p for p in op if p[0] in (0, w - 1) or p[1] in (0, h - 1)]
    if edge_ring:
        probs.append(('aviso', f'{len(edge_ring)} pixels na borda do quadro (margem de 1 px)'))
    cols = {px[p][:3] for p in op}
    if len(cols) > 12:
        probs.append(('GRAVE', f'{len(cols)} cores: ruído (meta 5-10)'))
    elif len(cols) < 4:
        probs.append(('aviso', f'só {len(cols)} cores: chapado'))
    black = [p for p in op if px[p][:3] == (0, 0, 0)]
    if black:
        probs.append(('aviso', f'{len(black)} pixels #000000 (contorno deve ser cor escura do material)'))

    def nb(p):
        x, y = p
        return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

    border = [p for p in op if any(q not in op for q in nb(p))]
    inner = [p for p in op if p not in border]
    if inner:
        lb = sum(lum(px[p]) for p in border) / len(border)
        li = sum(lum(px[p]) for p in inner) / len(inner)
        if lb > li * 0.8:
            probs.append(('GRAVE', f'contorno não destaca (borda {lb:.2f} x miolo {li:.2f})'))
        # luz de cima-esquerda: metade cima-esquerda do miolo mais clara que baixo-direita
        cx = sum(p[0] for p in inner) / len(inner)
        cy = sum(p[1] for p in inner) / len(inner)
        tl = [lum(px[p]) for p in inner if (p[0] - cx) + (p[1] - cy) < 0]
        br = [lum(px[p]) for p in inner if (p[0] - cx) + (p[1] - cy) > 0]
        if tl and br and sum(tl) / len(tl) < sum(br) / len(br) + 0.03:
            probs.append(('aviso', 'luz não vem de cima-esquerda (miolo cima-esq não é mais claro)'))
        # liso demais: miolo quase todo em áreas de cor única (sem material, sem grão)
        flat = sum(1 for p in inner if all(q in op and px[q][:3] == px[p][:3] for q in nb(p)))
        if flat > len(inner) * 0.55:
            probs.append(('aviso', f'miolo liso ({flat}/{len(inner)} pixels iguais aos 4 vizinhos): falta material'))
        # grão (só informação: pó e minério bruto têm muito, lingote tem pouco)
        lonely = sum(1 for p in inner if all(px[q][:3] != px[p][:3] for q in nb(p)))
        probs.append(('info', f'grão: {lonely}/{len(inner)} pixels do miolo diferentes dos 4 vizinhos'))
    ls = [lum(px[p]) for p in op]
    ratio = (max(ls) + 0.05) / (min(ls) + 0.05)
    if ratio < 2.5:
        probs.append(('GRAVE', f'contraste baixo (razão {ratio:.1f}; meta ≥ 2.5)'))
    bw = max(p[0] for p in op) - min(p[0] for p in op) + 1
    bh = max(p[1] for p in op) - min(p[1] for p in op) + 1
    if min(bw, bh) < 10:
        probs.append(('aviso', f'achatado/estreito ({bw}x{bh}; itens do vanilla ocupam ≥ 10 nas duas direções)'))
    if len(op) < 80:
        probs.append(('aviso', f'pequeno no slot ({len(op)} pixels; pó de redstone tem ~110)'))
    score = max(0, 100 - sum(15 if s == 'GRAVE' else 5 if s == 'aviso' else 0 for s, _ in probs))
    mean = tuple(sum(px[p][i] for p in op) / len(op) for i in range(3))
    return score, probs, mean


def main(args):
    family = '--family' in args
    files = [a for a in args if not a.startswith('--')]
    means = {}
    worst = 100
    for f in files:
        s, probs, mean = check(f)
        worst = min(worst, s)
        means[f] = mean
        print(f'{s:3d}  {f}')
        for sev, msg in probs:
            print(f'     {sev}: {msg}')
    if family and len(files) > 1:
        names = list(means)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if means[a] and means[b]:
                    d = sum((means[a][k] - means[b][k]) ** 2 for k in range(3)) ** 0.5
                    if d < 40:
                        print(f'  família: {a.split("/")[-1]} e {b.split("/")[-1]} parecidos em 1x (distância {d:.0f}, meta ≥ 40)')
    return worst


if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1:]) >= 80 else 1)
