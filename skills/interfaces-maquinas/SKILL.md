---
name: interfaces-maquinas
description: Use ao criar, melhorar ou redesenhar a interface (Screen/GUI) que abre ao clicar com o botão direito numa máquina do mod, no NeoForge 1.21.1.
---

# Interfaces das máquinas

A interface de cada máquina é uma continuação do modelo dela. Quem abre a tela tem que sentir que está olhando para dentro daquela máquina. Todas as telas são da mesma família: mesmo painel, mesmas abas, mesmos slots.

Esta skill junta o processo de criação de telas com o padrão aprovado pelo usuário no Projeto Fenda. Se um pedido novo contrariar uma regra daqui, vale o pedido; atualize a skill se ele virar padrão.

## 1. Antes de começar

1. Leia a Screen e o Menu da máquina, as peças comuns (`client/FendaGui`, `MachineArt`, `MachineScreen`, `LaneDrum`, `PortsPanel`, `CardScreen`, `TabIcons`) e a textura do modelo.
2. As telas são **desenhadas no código** (`fill`, helpers), não em PNG de fundo. Mantenha assim; PNG só para ícones de aba (`textures/gui/tabs/`).
3. **Não mude a lógica**: slots, `ContainerData`, quick-move e o que cada botão faz continuam iguais. Mexa só no visual e no posicionamento. Se mudar a posição de um slot, mude no Menu e no desenho.
4. Liste em poucas linhas o que a máquina precisa mostrar (entradas, saídas, energia, progresso, fluido, faixas, upgrades).

## 2. Paleta

- Base de todas as telas: as constantes do `FendaGui` (`PANEL`, `LIGHT`, `DARK`, `BORDER`, `SLOT_*`, `SCREEN`, `AMBER`, `AMBER_DIM`, `CREAM`, `MUTED`, `OK`, `OFF`, `WARN`).
- O miolo temático usa também as cores da textura do modelo daquela máquina (ex.: cobre e brasa).
- Não invente cores. Se faltar um tom, use o mais próximo.
- Acento em no máximo ~10% da área.

## 3. Painel e tamanho

- Painel do `FendaGui` (luz falsa: cima/esquerda claro, baixo/direita escuro). Título simples centralizado, sem faixa de cabeçalho nem LED de status.
- Largura: 176 no padrão; telas temáticas ainda não redesenhadas usam 216; novas ou redesenhadas usam 266 (ver abaixo). A tela pode crescer em pixels de GUI (`imageWidth`/`imageHeight`) quando o conteúdo pede; **nunca** zoom ou escala.
- Limite: caber em 427×240. Se passar, divida em abas.
- Espaçamento folgado (aprovado na fornalha em 2026-12-14, ver `FurnaceScreen`): largura 266, vãos de 6 a 7 px, cada área em um sub-painel (`FendaGui.well`), friso (`FendaGui.rule`) sob o título e acima do inventário. Usar este em telas novas ou redesenhadas.
- A altura se ajusta ao conteúdo: sem espaço vazio embaixo, e a faixa amarela/preta sempre inteira abaixo da última linha.
- Inventário do jogador centralizado embaixo, no lugar padrão, separado da área da máquina.
- Se algo ficar apertado ou amontoado, aumente a tela, separe os slots ou use abas.

## 4. Texto

- **Sem texto de tutorial.** A tela mostra só dados, estado e controles. Regras vão no documento de design.
- Quase nenhum texto fixo: números vão para a tooltip ao passar o mouse (energia: `X FE / Y FE`).
- Cada informação aparece uma vez só.

## 5. Abas (à esquerda)

Nesta ordem, quando existirem: **Principal** (ícone da máquina), **Portas**, **Melhorias**, **XP** (só máquinas que produzem XP).

### Principal

- Barra de energia vertical à esquerda, processo no centro, entradas à esquerda e saídas à direita dele.
- Sem coluna de módulos nem painéis laterais.
- No lugar da seta, um **miolo temático animado** por máquina (padrão `AlloyForgeScreen.chamber`): fornalha com tubo de vidro e bobina; britador com funil, rolos e pó; misturador com cuba e pá. Com faixas, um miolo pequeno por faixa.
- Setas de progresso mantêm o formato de blocos de CRT, com contorno escuro e bloco apagado claro.
- A tela conversa com o monitor do modelo 3D: mesmos ícones e mesma ideia de progresso e energia.

### Faixas

- Faixas são faces do tambor (`LaneDrum`): painel à esquerda com número, item, barra e luz; só a face de frente, parada, tem slots. Reaproveite a peça comum.
- "Distribuir igualmente" é uma chave liga/desliga no canto superior direito, só com 2+ faixas.
- Tooltip da faixa só quando ela está trabalhando.

### Melhorias

- Sub-abas: **Pesquisa** (slots de cartão, linha do cartão com engrenagem e A/B; pontos na `CardScreen`), **Faixas** (3 slots de kit em ordem), **Resumo** (duas colunas, só o valor atual, âmbar quando mudou; o valor base fica na tooltip).
- Toda tela nova com Cartão de Engenharia reaproveita isso. Não invente editor de pontos nem ícones de aba novos.

### Portas

- Um sistema para todas as máquinas (`PortsPanel`, `port/PortConfig`). Barra de recurso no topo com Copiar/Colar à direita; título "Portas · <recurso>".
- Uma cruz de faces vista de frente, ponto âmbar na frente, bloco vizinho desenhado na face.
- Pincéis: **Entrada / Saída / Ambos / Desligado**; clique direito desliga. Azul entrada, laranja saída, verde ambos, e essas cores só aparecem nesta aba. Empurrar/Puxar por recurso, só onde dá para ejetar.
- Multibloco: clique pinta o lado inteiro, Shift+clique só aquele bloco; ícone "i" ao lado de Copiar/Colar explica; sem texto fixo.

### Memória de aba e monitor do bloco

- A máquina lembra a última aba (e sub-aba) em que o jogador clicou, salva no block entity, e abre direto nela (`A_TAB`, `lastView`). Gravar só no clique do jogador, nunca em `setTab` (os prints de desenvolvimento usam `setTab`).
- O monitor do bloco mostra essa aba em versão simplificada (`client/FurnaceMonitor`): faixa com as 4 abas e a lembrada acesa, e o resumo embaixo, sem texto além de números essenciais. Barras de progresso do monitor são pontilhadas (blocos de 3 com 1 de vão); a de energia é contínua. Dados vão por pacote próprio, a cada 10 ticks e só quando mudam.

**Padrão comum (fornalha e terminal):** o block entity guarda `lastView`; só o clique do jogador grava (ação própria, nunca a que sincroniza a visão atual); o monitor mostra a faixa de abas com a lembrada acesa e o resumo dela; dados que só o servidor tem vão por `FurnaceMonitorPayload` para quem implementa `MonitorHolder`; barras com `MachineDisplay.dots`. Máquina sem abas (Núcleo) não tem memória de aba. Confira de cima, dentro do jogo, se viseira ou moldura não escondem o monitor.

## 6. Elementos

- Slots 18×18 afundados (cores `SLOT_*`). Borda colorida indica o tipo do item. Slot de saída se destaca.
- Barra de energia com trilho; progresso com trilho escuro e parte cheia em `AMBER`.
- Barra de líquido tem botão de descartar embaixo (dois cliques).
- Áreas relacionadas agrupadas em sub-painéis recuados; alinhamento em grade de 2 px; nada encostando na borda.
- Mesmos tamanhos de slot, barra e botão em todas as máquinas.
- Ação de máquina nunca usa os ids 11/12 (reservados aos tanques em `FendaNetwork`).

## 7. Fluxo de trabalho

1. Ler o código e as texturas (seção 1).
2. Propor o layout em texto (`x, y, largura, altura`) ou prévia e **esperar confirmação**.
3. Implementar na Screen (e no Menu só se as posições mudarem).
4. Compilar (`JAVA_HOME=~/.local/jdks/temurin21 ./gradlew build`).
5. Tirar print com `tools/shoot.sh <shot> <segundos> <saida.png>` e conferir com o checklist.
6. Antes de copiar o jar para a instância, confirmar que o Minecraft está fechado.

## 8. Checklist

- [ ] Abas à esquerda na ordem certa?
- [ ] Sem texto de tutorial; números na tooltip?
- [ ] Nada apertado e sem espaço vazio embaixo?
- [ ] Só cores do `FendaGui` e da textura da máquina; acento ≤ ~10%?
- [ ] Miolo temático combina com o modelo 3D?
- [ ] Slots afundados e saída destacada?
- [ ] Energia e progresso com trilho e tooltip?
- [ ] Peças comuns reaproveitadas (tambor, Portas, cartão)?
- [ ] Posições dos slots no desenho batem com o Menu?
- [ ] A lógica da máquina continua igual?
