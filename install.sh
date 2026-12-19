#!/usr/bin/env bash
# Instala a configuração do Claude Code deste repositório em ~/.claude.
set -e
D="$(cd "$(dirname "$0")" && pwd)"
mkdir -p ~/.claude
[ -f ~/.claude/settings.json ] && cp ~/.claude/settings.json ~/.claude/settings.json.bak
cp -rv "$D/settings.json" "$D/hooks" "$D/skills" ~/.claude/
cp -v "$D/user-CLAUDE.md" ~/.claude/CLAUDE.md
chmod +x ~/.claude/hooks/*.sh 2>/dev/null || true
if command -v claude >/dev/null 2>&1; then
  claude plugin marketplace add JuliusBrussee/caveman || true
  claude plugin install caveman@caveman || true
else
  echo "Comando 'claude' não encontrado: instale o Claude Code e rode este script de novo."
fi
echo "Pronto. Falta apenas o login: abra o Claude Code e rode /login."
