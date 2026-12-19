---
name: maquinas-blockbench
description: Use ao criar, melhorar ou texturizar modelos de máquinas do mod no Blockbench (via MCP), inclusive máquinas novas sem imagem de referência.
---

# Máquinas do mod no Blockbench

Toda máquina do mod segue o mesmo estilo industrial-tecnológico: carcaça escura com bastante profundidade, um "coração" visível que mostra o que a máquina faz, uma tela de interface e luzes laranja só nos detalhes. Se existir uma imagem em `referencias/`, use como inspiração, mas as regras abaixo valem mesmo sem referência.

## Antes de modelar

1. Descreva em 2–3 frases o que a máquina faz.
2. Escolha o **coração visual**: o mecanismo que fica à mostra e conta a função (bobina de plasma, prensa, engrenagens, tanque com fluido, braço robótico, cristal flutuando). É a peça mais detalhada do modelo.
3. Confirme o formato do projeto (Java Block, Bedrock ou GeckoLib) e respeite os limites dele (ver "Limites técnicos").

## Estrutura padrão (máquina de 2 blocos de altura)

De baixo pra cima:

- **Base (2–3 px)**: pé recuado ou faixa de aviso em diagonal laranja/preto. Nunca uma caixa lisa encostando no chão.
- **Corpo inferior**: moldura com colunas laterais e a **tela** recuada no centro.
- **Junta**: um anel ou friso separando os dois blocos, levemente mais largo ou mais estreito que o corpo.
- **Corpo superior**: câmara aberta ou com vidro mostrando o coração visual, com colunas nos cantos.
- **Topo**: tampa com friso ou faixa de luz laranja.

Máquinas de 1 bloco seguem a mesma lógica comprimida: base, moldura com tela ou janela, coração visível e tampa.

## Profundidade (a regra mais importante)

- Mínimo de **3 camadas** na frente: moldura externa → painel recuado 1–2 px → componentes internos.
- Nenhuma face grande lisa. Quebre com painéis separados, colunas, parafusos, grades, canos ou dutos.
- Peças devem se sobrepor e sair da carcaça (bobinas, canos, braços), não só ficar dentro de uma caixa.
- Laterais e traseira também recebem detalhes: grades de ventilação, conectores de cabo, painéis de acesso.

## Paleta (a da própria máquina)

Cada máquina mantém as cores que já tem. Não invente cores novas nem troque a paleta.

1. Antes de mexer na textura, abra a textura atual da máquina que está sendo editada e extraia todas as cores únicas dela (ignorando pixels transparentes).
2. Separe em grupos: tons da carcaça (do mais escuro ao mais claro), tons de acento/luz e cores de estado (ok, alerta, info).
3. Use essas cores como base. Os únicos tons novos permitidos são as misturas entre tons vizinhos da paleta, para o degradê.
4. Use todos os tons da carcaça (nunca um cinza só) e deixe os acentos em no máximo ~10% da área visível, só em luzes e detalhes.
5. Se a máquina ainda não tiver textura, pare e pergunte quais cores usar antes de pintar.

## Textura

- **32 px por bloco** (2 texels por px do modelo), mesma densidade em todas as faces. Nada de pixels esticados. Aprovado em 2026-12-14: em 16 px a granulação ficou grossa demais.
- Cada face tem iluminação falsa: **degradê suave** do canto de cima/esquerda (claro) para o de baixo/direita (escuro), com borda de 1 texel nesses tons.
- Variação discreta nos painéis: grão leve (mistura de ~10% com o tom vizinho, nunca salto de um tom inteiro), rebites e juntas nítidos. Nada de cor sólida chapada nem de ruído grosso.
- Parafusos de 1 px nos cantos dos painéis, linhas de junta entre painéis.
- Laranja só onde há luz: faixas, LEDs, núcleo do coração, contorno de botões. Luzes com o núcleo mais claro no centro e o tom escuro nas bordas.
- Marque as luzes como emissivas quando o formato permitir (textura `_e`/emissive ou camada de brilho).

## Multiblocos já existentes

Para repintar sem refazer a geometria, use `tools/armazem_v2.py` como modelo: lê o JSON do jogo, pinta um atlas (2 texels por px, degradê) pelo material de cada face e mantém as texturas de ícone.

## Tela

A tela é uma interface de verdade, não um retângulo colorido:
- Moldura escura com cantos laranja.
- Cabeçalho com o nome da máquina.
- Ícone do item ou receita, barra de progresso, indicador de energia e um LED de status.
- No jogo, a tela do bloco mostra a **última aba aberta** da interface, simplificada, com as 4 abas em cima e a lembrada acesa (modelo: `client/FurnaceMonitor`). Na textura, deixe a tela vazia (fundo e cantos).
- Confira dentro do jogo se peças salientes abaixo da tela não escondem a parte de baixo do conteúdo.
- Fundo quase preto `#0e0e12` pra destacar os elementos.

## Cristais, fendas e o que flutua

O usuário quer cara de Minecraft, em blocos. Caixas giradas em 45° ficaram quadradas demais; os cristais facetados em OBJ ele achou bonitos, mas "não se encaixam na máquina"; achou a parte central "muito desenhada". Aprovados: aglomerados de blocos retos alinhados aos pixels, parados no berço (`cluster()` em `tools/armazem_v2.py`), e a fenda em cubos como a do `/fenda abrir` (`RiftRenderer.contained`). A Semente gira como giroscópio (pedido dele): peças em modelos separados. O gerador OBJ (`armazem_cristais.py`) está em `backup-antes-terminal-3x2.tgz`.

## Fluxo de trabalho

Faça em etapas e mostre o resultado a cada uma:

1. **Geometria (blocagem)**: monte a estrutura e o coração só com cores lisas. Tire um print pelo MCP de frente e em 3/4.
2. **Autoavaliação**: rode o checklist abaixo. Corrija antes de seguir.
3. **Textura**: aplique a paleta e as regras de textura. Print de novo, frente e 3/4.
4. **Autoavaliação**: checklist de novo. Compare com outras máquinas já prontas do mod pra manter consistência.
5. **Animação (opcional)**: coração girando, pulsando ou se movendo; luzes piscando; barra de progresso.
6. Exporte no formato do projeto e informe os arquivos gerados.

## Checklist

- [ ] Tem 3+ camadas de profundidade na frente?
- [ ] Alguma face grande ficou lisa? (se sim, quebrar)
- [ ] O coração visual deixa claro o que a máquina faz?
- [ ] Usei vários tons de cinza com luz falsa nas bordas?
- [ ] O laranja ocupa só os detalhes de luz (≤10%)?
- [ ] A tela tem cabeçalho, ícone, progresso e status?
- [ ] Textura toda em 32 px por bloco, lisa, sem esticar?
- [ ] Lateral e traseira têm detalhes?
- [ ] Combina com as outras máquinas do mod?

## Limites técnicos

- **Java Block Model (NeoForge)**: cubos dentro de -16 a 32 em cada eixo; rotação em um eixo só, de -45 a 45 em passos de 22,5°. Use cubos finos em vez de rotações estranhas.
- **GeckoLib / Bedrock**: rotações livres e animação, mas mantenha a contagem de cubos razoável pra não pesar.
- Sempre confira o modelo dentro do jogo, porque a iluminação do Minecraft muda bastante o visual.
