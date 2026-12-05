$ErrorActionPreference = "Stop"
$repo = $PSScriptRoot
$cfg  = Join-Path $env:USERPROFILE ".config\opencode"
New-Item -ItemType Directory -Force $cfg | Out-Null
Copy-Item "$repo\opencode.json.template" "$cfg\opencode.json" -Force
Copy-Item "$repo\AGENTS.md" "$cfg\AGENTS.md" -Force
foreach ($d in "skills","commands","agents") {
  robocopy "$repo\$d" "$cfg\$d" /E /NFL /NDL /NJH /NJS | Out-Null
}
robocopy "$repo\skills" "$env:USERPROFILE\.agents\skills" /E /NFL /NDL /NJH /NJS | Out-Null
Push-Location $repo; npm install --no-audit --no-fund; Pop-Location
Write-Host "Restaurado. Defina GITHUB_TOKEN, FIRECRAWL_API_KEY e HARBOR_BASE_URL antes de abrir o opencode."
