---
name: fenda-pixel-art
description: Draw Minecraft-style 16x16 item and block textures by hand-placed pixel grids (not procedural noise), check them with a lint script, and compare them side by side with vanilla textures before approval. Use when creating or redoing any texture for the Fenda mod (or any Minecraft mod), when the user says textures/items look ugly, or asks for pixel art for items, dusts, ingots, ores, chips.
---

# Pixel art de Minecraft (16x16) — Fenda

Por que existe: a arte gerada por fórmula (ruído, formas geométricas) ficou borrada, sem silhueta e sem
luz coerente. O vanilla é desenhado à mão. Esta skill troca a fórmula por **grade desenhada** + **paleta com
rampas** + **checagem** + **prancha lado a lado com o vanilla**, e só segue com aprovação do usuário.

## Regras de arte (valem para todo item)

1. **Grade à mão.** Cada textura é uma lista de 16 strings de 16 caracteres; cada letra é um tom da paleta,
   `.` é transparente. Nada de ruído aleatório decidindo pixel. Variação entre itens irmãos = paleta e
   detalhes desenhados (sobreposições), não aleatoriedade.
0. **Não reinventar a roda (decisão do usuário).** Item que o jogador já conhece (lingote, pó, vara, fragmento,
   disco) usa a silhueta e a estrutura de luz de um item vanilla parecido: extraia os tons do vanilla em ordem de
   luminância (A = mais escuro) para uma grade e recolora com a nossa rampa. O toque do mod = cor, luz, mudança de
   matiz e 1 detalhe (brilho, cristal extra, ponta brilhando). Formato inventado do zero soou "estranho"
   (lingote de frente = tijolo; losango = sabonete; bastões = manteiga). Molde por item: lingote → iron_ingot,
   disco → music_disc_*, cristal → amethyst_shard, vara → blaze_rod.
2. **Silhueta primeiro.** O item tem que ser reconhecível só pela forma preenchida de uma cor. Família
   de itens (todos os pós, todos os lingotes) divide a mesma silhueta, como no vanilla; o que distingue é
   a paleta e o acabamento.
3. **Luz de cima à esquerda.** Brilho no topo/esquerda, sombra embaixo/direita. Sempre.
4. **Contorno seletivo colorido.** Borda é a cor do material bem escura, nunca `#000000`. Mais escura
   embaixo/direita (lado da sombra), um tom acima no topo/esquerda.
5. **Rampas de 4 a 6 tons com mudança de matiz.** Ao clarear, puxa o matiz para amarelo/laranja; ao
   escurecer, para azul/roxo. Saturação maior nos meios-tons, menor nos extremos. Use `ramp()` do
   `pixart.py` como ponto de partida e ajuste à mão.
6. **Poucas cores.** 5 a 10 por item (o pó de redstone usa 7). Mais que 12 é ruído.
7. **Sem pixel solto por acidente.** Pixel isolado só se for intencional (brilho especular, faísca).
8. **Margem de 1 px** no quadro 16x16 para itens pequenos (pós, gemas). Ferramentas podem encostar.
9. **Alfa binário** (0 ou 255). Nada de semitransparência em item.
10. **Acabamento conta o material:** metal = brilho especular branco puntual + rampa fria/quente; cristal =
    faces planas com aresta clara; fosco = sem destaque forte (o tom mais claro fica baixo); brilhante
    (fósforo, glowstone) = destaques saturados.
11. **Ler em 1x.** O que importa é o tamanho real no inventário. Se em 1x dois itens se confundem, a
    paleta deles está perto demais.

## Ferramentas (em `scripts/`)

- `pixart.py` — biblioteca: `ramp(base_hex, n, hue_shift)`, `draw(rows, pal)` → `PIL.Image`,
  `over(img, rows, pal)` para sobrepor detalhes. **Copie para `tools/` do projeto** (o build do mod não
  pode depender de `~/.claude`).
- `check.py a.png b.png ... [--family]` — checa tamanho, alfa, margem, nº de cores, preto puro, contorno
  mais escuro que o miolo, luz de cima-esquerda, contraste, pixels salpicados; com `--family` acusa itens
  irmãos de cor média parecida demais. Dá nota 0–100 por item. Meta: ≥ 80 sem avisos graves.
  Pega erro técnico (tamanho no slot, contorno, luz, alfa, irmãos parecidos); **beleza só a prancha decide.**
  Calibrado: pós, lingote e diamante do vanilla tiram 95–100.
- `sheet.py out.png --ours a.png b.png ... --ref redstone glowstone_dust ...` — prancha: cada textura em 8x
  sobre slot de inventário, e uma faixa em 1x e 2x sobre fundo claro e escuro do jogo. `--ref` lê as
  texturas vanilla direto do jar do cliente (`~/.gradle/caches/neoformruntime/artifacts/minecraft_*_client.jar`,
  ou `--jar`). Referência visual e molde de silhueta (regra 0); a cor é sempre nossa.

## Fluxo

1. Escolha a família e as referências vanilla (pós → redstone, glowstone_dust; lingotes → iron_ingot,
   copper_ingot; brutos → raw_iron, raw_copper; minérios → iron_ore, copper_ore, diamond_ore).
2. Desenhe a silhueta-base da família (uma grade) e uma paleta de rampas por item.
3. Gere os PNG, rode `check.py --family`, corrija até passar.
4. Gere a prancha com `sheet.py`, **olhe a imagem** (Read) e corrija o que estiver feio em 1x.
5. Mostre a prancha ao usuário e espere aprovação antes da próxima família.
6. Aprovado: ligue no gerador de assets do mod e confira no jogo com print.
