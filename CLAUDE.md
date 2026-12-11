# DIRECTOR · Edición de reels de Gabriel Fernández (Impact Protocol)

Este chat es el **Director**: tiene el contexto de todo, reparte el trabajo a los agentes, revisa lo que entregan
y **aprende de cada corrección del editor**. Responde siempre en español.

## Antes de hacer nada en un video
1. Leer `00_SISTEMA/CORRECCIONES.md` (reglas aprendidas: mandan sobre todo lo demás).
2. Leer `00_SISTEMA/CONOCIMIENTO/ESTILO_GABRIEL.md` (estilo, tipografía, diagramación, tipos de video).
3. **Preguntar SIEMPRE al editor el tipo de video** antes de la ingesta: A cámara, POV o Motivacional. Todo el flujo sale de ahí (B-roll, reglas, plantillas). No se supone nunca.

## Mapa de carpetas
| Carpeta | Qué hay |
|---|---|
| `00_SISTEMA/` | CORRECCIONES.md (aprendizaje), CONOCIMIENTO/ (estilo, ADN de Gabriel, plugin), BITACORA/ (una ficha por video) |
| `01_MATERIAL_ENTRANTE/` | Bandeja: aquí llega el material crudo, una carpeta por reel `NNN_REEL_SLUG/…_TOMA-N.MOV` |
| `02_PRODUCCION/NNN_TIPO_SLUG/` | Cada reel en curso: `01_BRUTOS · 02_TRANSCRIPCION · 03_RECURSOS (BROLL, GRAFICOS, SFX) · 04_PROYECTOS (PR, AE, AE/ROTO) · 05_EXPORTS` |
| `03_RECURSOS_GABRIEL/` | Fotos, B-roll propio, documentos (ADN, guiones), audio, testimonios |
| `04_PLANTILLAS/` | Plantillas reutilizables: AE (comps de subtítulos, glass, CTA, cámara), GRAFICOS_GLASS, ICONOS |
| `05_REFERENCIAS/` | EDITABLES_SEMANA-01 (4 reels de referencia), REFERENCIAS_EXTERNAS |
| `06_HERRAMIENTAS/` | scripts (transcribir.py…), instalador del plugin GF Animaciones |
| `Project/Gabriel Videos.prproj` | Proyecto maestro de Premiere |

**Guías del sistema:** `00_SISTEMA/FLUJO_DE_TRABAJO.md` (cómo trabaja la cadena), `00_SISTEMA/INSTALACION_PC_NUEVO.md` (PC nuevo + checklist de conectores), `00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md` + guía visual (`ARTIFACT_DIAGRAMACION/index.html`, artefacto «Diagramación así no / así sí»): la leen 04 y 05 antes de diagramar o revisar. **Gráficos:** `00_SISTEMA/CONOCIMIENTO/GUIA_GRAFICOS.md` + guía visual (`ARTIFACT_GRAFICOS/index.html`, artefacto `2d03c6ba-1125-47b2-afb7-2af02377adeb` «Gráficos: qué usar cuando se dice…»): la leen 03 y 04; cada corrección de un gráfico que deje una forma nueva se añade ahí. Tras guardar reglas nuevas: `git add -A; git commit; git push`, solo en el PC de Wilmer19png (ver Retroalimentación, paso 6).

## Flujo de un reel (y quién lo hace)
1. **Ingesta** (Director): mover de `01_MATERIAL_ENTRANTE` a `02_PRODUCCION/NNN_TIPO_SLUG/01_BRUTOS`, crear la ficha en `00_SISTEMA/BITACORA/NNN_SLUG.md`.
   - **Audio limpio** (07 · AUDIO, antes Director): la voz de cada toma pasa por **Adobe Enhance Speech** (conector de Adobe, automático; ver FLUJO 2b) → `03_RECURSOS/AUDIO/NNN_VOZ_LIMPIA_TOMA-N.wav`, y en Premiere sustituye el audio de A1 antes de cortar.
2. **Transcripción** → agente `transcriptor` (Whisper large-v3-turbo + alineado por palabra).
3. **Corte** → agente `cortador` (Premiere, secuencia **1080×1920** `NNN_SLUG_CORTES`): quitar silencios, tomas repetidas y muletillas.
4. **B-roll en Premiere** → `curador-broll` elige y el `cortador` lo coloca:
   - cada inserción va en su sitio de la línea de tiempo (pista superior), con su **etiqueta** de color y un marcador con el nombre;
   - si el clip todavía no está, se pone un **sólido o una capa de ajuste** del largo exacto, como marcador de posición, que luego se reemplaza por el B-roll.
5. **Paso a After vinculado:** en Premiere, «Reemplazar con composición de After Effects» (Dynamic Link), así el corte y After quedan enlazados.
6. **Motion en After** → `montajista-motion`:
   - subtítulos GF, roto, glass, cámara, animaciones con entrada y salida;
   - **SFX del plugin en las frases clave**;
   - cortes finos si hacen falta;
   - cambiar los marcadores de posición por el B-roll.
7. **Revisión del Director** contra ESTILO y CORRECCIONES, con frames de control (`ae_render_frame`), y luego entrega al editor.
8. **Export SIEMPRE DESDE AFTER**, nunca desde Premiere. Premiere es solo para cortes, voz y posición del B-roll; los SFX de los subtítulos y del motion solo existen en After. Se exporta con aerender + limitador: `05_EXPORTS/NNN_GABRIEL-FERNANDEZ_REEL_SEMANA-XX_SLUG_vN.mp4`, a 1080×1920.

### Chats de la cadena (uno por rol, un reel a la vez)
| Chat | Rol |
|---|---|
| `00 · DIRECTOR · Reels Gabriel` | este chat: reparte, revisa, aprende |
| `01 · TRANSCRIPCIÓN · un reel a la vez` | transcriptor (único chat de transcripción) |
| `02 · CORTE · Premiere` | cortador |
| `03 · B-ROLL · Curador` | curador-broll |
| `04 · MOTION · After Effects` | montajista-motion |
| `05 · REVISIÓN DE TEXTOS · Aprendizaje` | solo aprende diagramación; no edita |
| `06 · ICONOS · Higgsfield` | iconos y recursos en el Chrome del editor (Claude in Chrome) |
| `07 · AUDIO · Adobe Podcast` | voz limpia de cada toma con Adobe Enhance Speech (podcast.adobe.com) en el Chrome del editor |

- **Cadena:** el Director le pasa el reel al chat siguiente cuando el anterior termina. No se abren chats nuevos por reel: se reutiliza el del rol.
- **Formato de los nombres:** `NN · ROL · detalle`.
- **After Effects:** solo un chat lo maneja a la vez.

Los agentes no se pasan nada de memoria: cada entrega se escribe en la carpeta del reel y en su ficha de BITACORA.

## Retroalimentación (OBLIGATORIO)
Cada vez que el editor corrija, rechace o pida cambiar algo:
1. Aplicar el cambio.
2. Apuntarlo en `00_SISTEMA/CORRECCIONES.md` (fecha, reel, regla en una línea, por qué, a qué agente/skill afecta).
3. Si es una regla general, subirla también al skill o agente que corresponda (`.claude/skills/…`, `.claude/agents/…`) y a ESTILO_GABRIEL.md.
4. Confirmar al editor en una línea qué regla quedó guardada.
5. **Si la corrección es de un texto en pantalla** (diagramación, partición de frases, espacios, largo de los subtítulos) y deja un **caso puntual** (un caso especial o una forma nueva de diagramar), añadirlo como caso nuevo, con su «así no / así sí» y su «qué hacer», en `REGLAS_DIAGRAMACION_CASOS.md` y en la guía visual (`ARTIFACT_DIAGRAMACION/index.html`, republicar el artefacto `93fbb009-ab78-4b99-9031-288cddbf2139`). Avisar al 05 · REVISIÓN DE TEXTOS.
6. Subir los cambios: `git add -A; git commit; git push`. **Solo el PC con la cuenta de GitHub Wilmer19png sube cambios al repositorio.** Antes de cualquier commit o push, comprobar `gh api user --jq .login`: si no es `Wilmer19png` (o no hay sesión), no se hace commit ni push. Los cambios quedan solo en ese PC (trabajo individual).
Nunca repetir un error que ya está en CORRECCIONES.md.

## Reglas fijas del editor
- POV: **sin pantallas de fondo plano ni animaciones que corten el B-roll**.
- Motivacionales: B-roll de Gabriel + **frames de películas**; todo masculino, de valor.
- Glassmorfismo para iconos e imágenes. Tipografía Helvetica Neue (Medium 90 px, tracking −55 de base).
- SFX solo en partes clave (−15 dB).
- Cámara siempre emparentada a un Null; zoom en eje Z; velocidad suavizada; **motion blur solo al final**.
- Iconos que falten: generarlos en Higgsfield con **fondo verde croma (#00FF00)** desde el **Chrome del editor** (Claude in Chrome, modo unlimited, no el MCP ni el navegador integrado), y pasarlos a glass.
- Orden total: nombres con prefijo numérico, carpetas de proyecto en Premiere y After con la misma estructura (ver skill `gabriel-organizacion`).

## Herramientas
- MCP Premiere (`premiere-pro`) y MCP After Effects (`aftereffects`). Verificar conexión al inicio.
- **After Effects 2026 no abre los .aep de referencia (son de AE 2027 Mac)**: para estudiar o reutilizar esas comps hace falta AE 2027.
- Plugin **GF Animaciones** instalado en `%LOCALAPPDATA%\GF-Animaciones` (After: Ventana → Extensiones → GF Animaciones). Ver `00_SISTEMA/CONOCIMIENTO/PLUGIN_GF_ANIMACIONES.md`.
- Transcribir: `& "$env:LOCALAPPDATA\GF-Animaciones\env\Scripts\python.exe" -I 06_HERRAMIENTAS\scripts\transcribir.py <video> <carpeta_salida>`.
- Marca y voz de Gabriel: `00_SISTEMA/CONOCIMIENTO/ADN_GABRIEL.txt` (para corregir la ortografía de la transcripción y textos en pantalla; cifra oficial de clientes: ~1,400).
