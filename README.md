# opencode-setup

Configuracao portatil do opencode: 8 skills, 2 commands, agente redteam e AGENTS.md.

## Restaurar em outra maquina

1. `git clone` deste repo
2. Exportar as variaveis: `GITHUB_TOKEN`, `FIRECRAWL_API_KEY`, `HARBOR_BASE_URL`
3. Rodar `.\install.ps1` (Windows) ou `./install.sh` (Termux/Linux)
4. Abrir o opencode

## Notas

- Segredos ficam em variavel de ambiente, nunca no repo.
- `harbor` aponta para pool local em 127.0.0.1:8787; sem o pool no ar, so esses modelos falham.`n- `superpowers` vem de `github:obra/superpowers` e exige git e rede no install.
- `reverse-engineer-anything` e `agent-reach` vem de `~/.agents/skills`, origem externa, nao reescritas aqui.
- `agents/redteam.md` depende dos MCPs de navegador para funcionar de verdade.

