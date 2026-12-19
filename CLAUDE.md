# Setup do Claude Code

Este repositório guarda a configuração pessoal do Claude Code do Carlos. Se você é o Claude Code lendo isto em um computador novo, instale tudo assim:

1. Rode `./install.sh` na raiz do repositório. Ele copia `settings.json`, `hooks/`, `skills/` e `user-CLAUDE.md` (como `~/.claude/CLAUDE.md`) para `~/.claude`, e instala o plugin `caveman@caveman`.
2. Se `settings.json` já existir em `~/.claude`, o script salva um backup em `settings.json.bak`.
3. Peça ao Carlos para rodar `/login`. Credenciais não estão neste repositório.
4. Peça para reiniciar o Claude Code, para carregar skills, hooks e plugin.

Não copie `.credentials.json`, `history.jsonl`, `projects/` nem `~/.claude.json` para este repositório.
