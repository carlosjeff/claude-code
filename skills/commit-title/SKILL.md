---
name: commit-title
description: Gera apenas o título de commit (Conventional Commits) com base nos arquivos alterados. Não executa commit. Use quando o usuário digitar /commit-title.
disable-model-invocation: true
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*)
---

Gere SOMENTE um título de commit para as alterações atuais do repositório.

## Contexto

- Status: !`git status --short`
- Diff staged: !`git diff --cached --stat`
- Diff não staged: !`git diff --stat`
- Commits recentes (estilo): !`git log --oneline -10`

## Passos

1. Se houver arquivos staged, considere apenas eles. Senão, considere todas as alterações (incluindo untracked).
2. Leia o diff relevante (`git diff --cached` ou `git diff`) para entender a intenção da mudança.
3. Gere um título no formato Conventional Commits: `tipo(escopo opcional): descrição`.
   - Tipos: feat, fix, refactor, chore, docs, test, style, perf, build, ci.
   - Máximo ~72 caracteres, modo imperativo, sem ponto final.
   - Siga o estilo dos commits recentes do repositório.
4. Gere o título em duas versões: português e inglês (mesmo tipo/escopo, só a descrição traduzida).
5. Responda apenas com os títulos em blocos de código, rotulados `PT` e `EN`. Opcionalmente, mais 2 alternativas curtas, também em PT e EN.

## Regras

- NUNCA execute `git commit`, `git add`, `git push` ou qualquer comando que altere o repositório.
- Se não houver alterações, diga isso e pare.
- Argumentos extras do usuário (dica de contexto): $ARGUMENTS
