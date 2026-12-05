#!/data/data/com.termux/files/usr/bin/sh
set -e
REPO="$(cd "$(dirname "$0")" && pwd)"
CFG="$HOME/.config/opencode"
mkdir -p "$CFG"
[ -f "$CFG/opencode.json" ] && cp "$CFG/opencode.json" "$CFG/opencode.json.bak-$(date +%Y%m%d-%H%M%S)"
cp "$REPO/opencode.json.template" "$CFG/opencode.json"
cp "$REPO/AGENTS.md" "$CFG/AGENTS.md"
for d in skills commands agents; do
  mkdir -p "$CFG/$d"
  cp -r "$REPO/$d/." "$CFG/$d/"
done
mkdir -p "$HOME/.agents/skills"
cp -r "$REPO/skills/." "$HOME/.agents/skills/"
command -v node >/dev/null 2>&1 || pkg install -y nodejs
npm install --no-audit --no-fund || echo "AVISO: npm install falhou, rode manualmente"
echo "Restaurado. Exporte GITHUB_TOKEN, FIRECRAWL_API_KEY e HARBOR_BASE_URL antes de abrir o opencode."
