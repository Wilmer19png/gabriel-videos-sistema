# Instalar el sistema en un PC nuevo

Guía para dejar un Windows nuevo funcionando al 100 % con el sistema de edición de reels de Gabriel:
Claude Code como Director + agentes, manejando **Premiere** y **After Effects** por MCP.

> Tiempo: ~1 h de esperas (el plugin GF descarga ~2 GB). Hazlo en orden.

---

## 0. Resumen: qué hacer en el otro PC
**Atajo: que Claude haga los pasos 1 a 3.** Lo único manual es instalar la app de Claude (claude.com/download) e iniciar sesión en ella. Después:
- abre la pestaña **Code** en cualquier carpeta (por ejemplo, Documentos);
- pega este mensaje (cambia la ruta del material pesado):

```
Prepara este PC para el sistema de reels de Gabriel:
1) Instala con winget lo que falte: Git, GitHub CLI, Node.js 24 o más, Python 3.12.
2) Ejecuta "gh auth login" (web) y espérame mientras inicio sesión en el navegador.
3) Clona Wilmer19png/gabriel-videos-sistema en "D:\BANCO DE PROYECTOS\21 Studios Workstation\Gabriel Videos".
   Si no hay acceso al repositorio, dímelo y copio la carpeta a mano.
4) Copia el material pesado desde <RUTA DEL DISCO O DRIVE> a las mismas carpetas (§3 de 00_SISTEMA/INSTALACION_PC_NUEVO.md).
5) Ejecuta 06_HERRAMIENTAS/setup/instalar_sistema.ps1 y dime qué falta.
6) Cuando termines, dime que abra esa carpeta en Claude Code para seguir desde el paso 4 de esta guía.
```
Tú solo tienes que: aceptar los avisos de Windows (UAC) de cada instalación, iniciar sesión en GitHub en el navegador (Claude nunca escribe contraseñas) y decir dónde está el material pesado.

**Paso a paso a mano:**

1. Instala **Claude** (app de escritorio), **Git** y **GitHub CLI** (§1). Inicia sesión en GitHub: `gh auth login`.
2. Clona el repositorio (§2) y copia el material pesado, sobre todo `06_HERRAMIENTAS/GF-Animaciones-Windows/datos/` (§3).
3. Abre Claude → pestaña **Code** → elige la carpeta del proyecto. Crea un chat y llámalo `00 · DIRECTOR · Reels Gabriel`.
4. Pega este primer mensaje:

```
Eres el Director del sistema de reels de Gabriel (lee CLAUDE.md).
Este es un PC nuevo: sigue 00_SISTEMA/INSTALACION_PC_NUEVO.md.
1) Ejecuta 06_HERRAMIENTAS/setup/instalar_sistema.ps1 y dime qué falta.
2) Cuando esté, guíame en los ajustes de After y Premiere (§5) y en el checklist de conectores (§7).
3) Haz la prueba final (§8): verifica Premiere y After.
4) Crea los chats de la cadena (01 a 06) según FLUJO_DE_TRABAJO.md.
```
5. Al terminar, **reinicia Claude** para que cargue los MCP nuevos.

**Quién sube cambios:** solo el PC con la cuenta de GitHub **Wilmer19png** hace commit y push al repositorio. Los demás PC trabajan en **individual**: pueden recibir el sistema (clonando, si tienen acceso de lectura, o copiando la carpeta) y hacer `git pull` para actualizarse. Lo que aprendan se queda en ese PC; nunca hacen commit ni push. El Director lo comprueba con `gh api user --jq .login`.

> La memoria personal de Claude (`~/.claude/projects/…/memory`) no viaja en el repositorio. Todo lo importante ya está en CLAUDE.md, CORRECCIONES y las guías.

## 1. Programas (instalar a mano)
| # | Programa | Cómo | Para qué |
|---|---|---|---|
| 1 | **Adobe Premiere Pro** y **After Effects** (2026) | Creative Cloud | Corte y motion. Los .aep de referencia son de AE 2027 (Mac): para abrirlos hace falta AE 2027 |
| 2 | **Claude** (app de escritorio, pestaña *Code*) | claude.com/download | El Director y los chats de cada rol |
| 3 | **Node.js 24 o más** | `winget install OpenJS.NodeJS` | MCP de After y de Premiere |
| 4 | **Python 3.12** | `winget install Python.Python.3.12` | Scripts (índices, volumen…) |
| 5 | **Git** + **GitHub CLI** | `winget install Git.Git` · `winget install GitHub.cli` | Bajar y subir este repositorio |
| 6 | **Helvetica Neue** (Medium y Bold) | Adobe Fonts / instalar fuente | Tipografía de los subtítulos |

## 2. Bajar el repositorio
```powershell
gh auth login
gh repo clone Wilmer19png/gabriel-videos-sistema "D:\BANCO DE PROYECTOS\21 Studios Workstation\Gabriel Videos"
```
Se puede usar otra ruta. Si cambias la letra de unidad, busca y cambia `D:\BANCO DE PROYECTOS` en los `.md` (no afecta al funcionamiento, solo a las rutas que citan).

## 3. Copiar lo que NO va en Git
El repositorio lleva el **sistema** (instrucciones, agentes, skills, conocimiento, bitácora, scripts, iconos). El material pesado se copia desde el disco de respaldo o Drive, **a la misma ruta**:

| Carpeta | Contenido |
|---|---|
| `06_HERRAMIENTAS/GF-Animaciones-Windows/datos/` | Instalador del plugin GF (2,9 GB). **Imprescindible.** |
| `03_RECURSOS_GABRIEL/` | Fotos, B-roll propio y de IA, documentos, testimonios |
| `04_PLANTILLAS/AE/` | Plantillas .aep (subtítulos, glass, CTA, cámara) |
| `05_REFERENCIAS/` | Editables de la semana 01 y referencias externas |
| `02_PRODUCCION/` | Solo los reels en curso que vayas a seguir |
| `Project/Gabriel Videos.prproj` | Proyecto maestro de Premiere |

## 4. Script de instalación (automático)
Desde la raíz del proyecto, en PowerShell:
```powershell
powershell -ExecutionPolicy Bypass -File .\06_HERRAMIENTAS\setup\instalar_sistema.ps1
```
Hace:
- comprueba Node, Python, Git, gh y Claude;
- instala el **MCP de Premiere** y su panel **MCP Bridge (CEP)**, y activa `PlayerDebugMode`;
- registra en Claude Code los MCP **premiere-pro** y **aftereffects**;
- instala el **plugin GF Animaciones** (si copiaste la carpeta `datos`).

Si algo falta, el script lo dice; instálalo y vuelve a ejecutarlo.

## 5. Ajustes dentro de Adobe (una vez)
**After Effects**
- Preferencias → Scripts y expresiones → ☑ **Permitir que los scripts escriban archivos y accedan a la red**.
- Ventana → Extensiones → **GF Animaciones** (comprobar que abre).

**Premiere Pro**
- Ventana → Extensiones → **MCP Bridge (CEP)**.
- Temp Directory = `%TEMP%\premiere-mcp-bridge` → *Save Configuration* → *Start Bridge* → *Test Connection*.

## 6. Skills y agentes
- **Del proyecto** (vienen en el repo, no hay que instalar nada): `.claude/skills/` (gabriel-subtitulos, gabriel-motion-ae, gabriel-organizacion, registrar-correccion) y `.claude/agents/` (transcriptor, cortador, curador-broll, montajista-motion).
- **De usuario** (se instalan con los conectores, ver §7): skills de Higgsfield (`higgsfield-generate`, etc.).

## 7. Checklist de conectores
Marca cada uno en la app de Claude (Ajustes → Conectores) o en el terminal (`claude mcp list`).

| ☐ | Conector | Imprescindible | Para qué | Cómo comprobarlo |
|---|---|---|---|---|
| ☐ | **MCP premiere-pro** | Sí | Corte, B-roll, marcadores, Dynamic Link | Con Premiere abierto: «verifica la conexión con Premiere» |
| ☐ | **MCP aftereffects** | Sí | Motion, subtítulos, render de frames, export | Con AE abierto: «dime la versión de After» |
| ☐ | **Navegador integrado** de Claude | Sí | Frame.io, Pinterest, PlayPhrase.me, Yarn, Higgsfield web | Abrir una página desde el chat |
| ☐ | **Artefactos** (claude-artifacts) | Sí | Guía visual de diagramación y hojas para el editor | Ya viene con la app |
| ☐ | **Higgsfield** (conector + skills) | Sí | Iconos con fondo verde y B-roll de IA (los iconos se generan en la web, modo unlimited) | «lista mis generaciones de Higgsfield» |
| ☐ | **Claude in Chrome** (extensión) | Opcional | Usar tus sesiones de Chrome (Pinterest, Drive) | Extensión instalada y conectada |
| ☐ | **Adobe** (conector) | Sí | **Voz limpia** (Enhance Speech por API: Claude sube, limpia y descarga solo), fuentes, PDFs | «verifica Adobe» |
| ☐ | **Google Drive** | Opcional | Bajar material que llega por Drive | Buscar un archivo |
| ☐ | **GitHub CLI** autenticado | Sí | Subir cambios del sistema | `gh auth status` |

**Cuentas en las que el editor inicia sesión él mismo** (Claude nunca escribe contraseñas): Frame.io, Pinterest, Higgsfield, Adobe Podcast, Creative Cloud.

## 8. Prueba final (5 min)
1. Abre la app de Claude → pestaña Code → carpeta del proyecto. Abre un chat nuevo y llámalo `00 · DIRECTOR · Reels Gabriel`.
2. Escribe: «verifica Premiere y After». Debe responder con las versiones.
3. En After: «renderiza un frame de prueba de cualquier comp». Debe devolver una imagen.
4. Transcribe un vídeo corto:
   ```powershell
   & "$env:LOCALAPPDATA\GF-Animaciones\env\Scripts\python.exe" -I 06_HERRAMIENTAS\scripts\transcribir.py <video> <carpeta_salida>
   ```
5. Crea los chats de la cadena (ver `FLUJO_DE_TRABAJO.md` §2).

## 9. Mantener el repositorio al día
**Solo en el PC de Wilmer19png.** Cuando el Director guarde reglas nuevas (CORRECCIONES, skills, agentes…), súbelas:
```powershell
git add -A; git commit -m "Reglas nuevas del reel NNN"; git push
```
En los demás PC: solo `git pull` para recibir lo nuevo. Si no tienen acceso al repositorio, se les copia la carpeta actualizada.
