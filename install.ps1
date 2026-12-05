$ErrorActionPreference = "Stop"
$repo = $PSScriptRoot
$cfg  = Join-Path $env:USERPROFILE ".config\opencode"
New-Item -ItemType Directory -Force $cfg | Out-Null
if (Test-Path "$cfg\opencode.json") {
  Copy-Item "$cfg\opencode.json" ("$cfg\opencode.json.bak-" + (Get-Date -Format "yyyyMMdd-HHmmss")) -Force
}
Copy-Item "$repo\opencode.json.template" "$cfg\opencode.json" -Force
Copy-Item "$repo\AGENTS.md" "$cfg\AGENTS.md" -Force
foreach ($d in "skills","commands","agents") {
  robocopy "$repo\$d" "$cfg\$d" /E /NFL /NDL /NJH /NJS | Out-Null
}
robocopy "$repo\skills" "$env:USERPROFILE\.agents\skills" /E /NFL /NDL /NJH /NJS | Out-Null
Push-Location $repo
npm install --no-audit --no-fund
if ($LASTEXITCODE -ne 0) { Write-Warning "npm install falhou (exit $LASTEXITCODE). Rode 'npm install' na pasta do repo manualmente." }
Pop-Location
Write-Host "Restaurado. Defina GITHUB_TOKEN, FIRECRAWL_API_KEY e HARBOR_BASE_URL antes de abrir o opencode."


