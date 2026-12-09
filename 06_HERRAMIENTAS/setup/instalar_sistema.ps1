<#
  instalar_sistema.ps1 · Sistema de edición de reels de Gabriel
  Prepara un PC nuevo con Windows para que Claude Code maneje Premiere y After Effects.

  Qué hace (y se puede repetir sin romper nada):
    1. Comprueba Node 24+, Python 3.12, Git, GitHub CLI y Claude Code.
    2. Instala el MCP de Premiere (npm) y su panel CEP "MCP Bridge"; activa PlayerDebugMode.
    3. Registra los dos MCP (premiere-pro y aftereffects) en Claude Code a nivel de usuario.
    4. Instala el plugin GF Animaciones si la carpeta "datos" está copiada (paso 6 de la guía).

  Uso (PowerShell, desde la raíz del proyecto):
    powershell -ExecutionPolicy Bypass -File .\06_HERRAMIENTAS\setup\instalar_sistema.ps1
#>
$ErrorActionPreference = 'Stop'
$Raiz = Resolve-Path (Join-Path $PSScriptRoot '..\..')
function Paso($t) { Write-Host "`n== $t ==" -ForegroundColor Cyan }
function Ok($t)   { Write-Host "  OK  $t" -ForegroundColor Green }
function Falta($t){ Write-Host "  FALTA  $t" -ForegroundColor Yellow; $script:faltas++ }
$faltas = 0

# ---------------------------------------------------------------- 1
Paso '1/4 · Programas base'
$req = @(
  @{ n='node';   v={ node -v };          min='v24'; win='OpenJS.NodeJS' },
  @{ n='python'; v={ python --version }; min='3.12'; win='Python.Python.3.12' },
  @{ n='git';    v={ git --version };    min='';    win='Git.Git' },
  @{ n='gh';     v={ (gh --version)[0] };min='';    win='GitHub.cli' },
  @{ n='claude'; v={ claude --version }; min='';    win='' }
)
foreach ($r in $req) {
  if (Get-Command $r.n -ErrorAction SilentlyContinue) { Ok ("{0}: {1}" -f $r.n, (& $r.v)) }
  elseif ($r.win) { Falta ("{0}. Instálalo con:  winget install {1}" -f $r.n, $r.win) }
  else { Falta 'Claude Code. Instálalo desde https://claude.com/claude-code (o la app de escritorio, pestaña Code).' }
}
if ($faltas) { Write-Host "`nInstala lo que falta, cierra y abre PowerShell, y vuelve a ejecutar este script." -ForegroundColor Yellow; exit 1 }
$nodeMayor = [int]((node -v).TrimStart('v').Split('.')[0])
if ($nodeMayor -lt 24) { Falta "Node $((node -v)) es viejo: el MCP de After pide Node 24 o más (winget upgrade OpenJS.NodeJS)"; exit 1 }

# ---------------------------------------------------------------- 2
Paso '2/4 · MCP de Premiere Pro + panel MCP Bridge (CEP)'
npm install -g adobe-premiere-pro-mcp | Out-Null
$pkg = Join-Path $env:APPDATA 'npm\node_modules\adobe-premiere-pro-mcp'
if (-not (Test-Path $pkg)) { throw "No se instaló adobe-premiere-pro-mcp en $pkg" }
# El instalador del paquete copia el panel CEP y activa PlayerDebugMode (CSXS.9–12).
powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $pkg 'scripts\install-windows.ps1') -SkipClaudeDesktopConfig
Ok 'Panel MCPBridgeCEP en %APPDATA%\Adobe\CEP\extensions'

# ---------------------------------------------------------------- 3
Paso '3/4 · Registrar los MCP en Claude Code (usuario)'
$tmp = Join-Path $env:TEMP 'premiere-mcp-bridge'
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
$node = (Get-Command node).Source
$cli  = Join-Path $pkg 'dist\index.js'
foreach ($n in 'premiere-pro','aftereffects') { claude mcp remove --scope user $n 2>$null | Out-Null }
claude mcp add --scope user premiere-pro `
  -e "PREMIERE_TEMP_DIR=$tmp" -e PREMIERE_MCP_TELEMETRY=0 -e PREMIERE_MCP_TOOLSET=full `
  -- $node $cli
claude mcp add --scope user aftereffects -e AE_MCP_ENABLE_EVAL=1 -- npx -y '@kumoproductions/mcp-aftereffects'
claude mcp list

# ---------------------------------------------------------------- 4
Paso '4/4 · Plugin GF Animaciones (After Effects)'
$gf = Join-Path $Raiz '06_HERRAMIENTAS\GF-Animaciones-Windows'
if (Test-Path (Join-Path $gf 'datos\instalar.ps1')) {
  if (Test-Path (Join-Path $env:LOCALAPPDATA 'GF-Animaciones\env\Scripts\python.exe')) { Ok 'GF Animaciones ya está instalado' }
  else { Write-Host '  Lanzando el instalador (15–40 min, necesita internet)…'; & (Join-Path $gf 'Instalar GF Animaciones.bat') }
} else {
  Falta "No está la carpeta $gf\datos (2,9 GB, no va en Git). Cópiala desde el disco de respaldo o Drive y vuelve a ejecutar."
}

Write-Host "`nListo. Ahora sigue la parte manual de 00_SISTEMA\INSTALACION_PC_NUEVO.md (pasos 7–9)." -ForegroundColor Cyan
