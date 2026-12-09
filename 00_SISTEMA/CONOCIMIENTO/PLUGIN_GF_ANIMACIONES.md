# Plugin GF Animaciones (After Effects) · cómo lo usamos

Instalado el 2026-12-07 en `C:\Users\wburi\AppData\Local\GF-Animaciones` (Python propio, faster-whisper large-v3-turbo,
alineado MMS_FA, rotoscopia RVM, ffmpeg, 2 GB de SFX y plantillas). Sin GPU NVIDIA: la roto va por CPU (lenta, usar en tramos cortos).
Panel: After → Ventana → Extensiones → **GF Animaciones** (reiniciar After la primera vez).
Documentación completa del autor: `%LOCALAPPDATA%\GF-Animaciones\biblioteca\ae\plugin\cep\LEEME.md`.

## Subtítulos (lo principal)
1. En la comp del reel, seleccionar la(s) capa(s) del A-roll (pueden ser varias tomas cortadas).
2. Módulo **Subtítulos** → "Cortar por": **Con IA** (usa `claude -p`, la sesión de Claude Code del PC) o **Inteligentes** (reglas).
   Tope interno 4 palabras / 24 letras; no corta en "de/que/en", no separa número+palabra, deja solas las palabras con énfasis.
3. Elegir preset de texto de la biblioteca (Palabra a palabra / Por líneas / Por letras). Cada uno lleva su SFX; **apagar el SFX**
   salvo en los bloques clave. En los bloques clave se ACTIVA (interruptor SFX del preset, −15 dB). Regla del editor, 2026-12-09.
4. Después: **diagramar a mano/por script** cada bloque según ESTILO_GABRIEL.md §4 (jerarquía de tamaños, escalonado, Bold en la clave).

## Rotoscopia (texto detrás de Gabriel)
Seleccionar la capa de video → Rotoscopia. Crea "ROTO · persona" + "ROTO · mate" encima; el mate se guarda en `ROTO/` junto al .aep
(**el proyecto debe estar guardado**). Hacer solo el tramo necesario (recortar la capa antes) porque sin NVIDIA tarda.
- **Parche 2026-12-07 (reel 055):** el ffmpeg del plugin ya no acepta `-vsync 0` y la roto escribía **0 fotogramas**. En
  `%LOCALAPPDATA%\GF-Animaciones\biblioteca\roto\matting_rvm_recorte.py` (línea 35) se cambió `'-vsync', '0'` por
  `'-fps_mode', 'passthrough'`. Copia del original: `matting_rvm_recorte.py.bak` en la misma carpeta. Si se reinstala o actualiza
  el plugin, volver a aplicarlo (o comprobar que el mate .mov no sale vacío).
- Por script (sin el panel): `python.exe` del entorno del plugin con `bin\` (ffmpeg) en el PATH; argumentos: video, primer fotograma, último
  fotograma, `0 0 1080 1920`, salida. El mate se monta como en el plugin: inicio = inicio de la capa base + fotograma/fps de la fuente, emparentado
  a un duplicado de la persona (mate de luma) y con el audio del duplicado apagado.

## SFX
Pestaña SFX: biblioteca `recursos/02_SFX` (00 FAVORITOS: Clics, UI, Whoosh, Impactos…). Nivel por defecto −15 dB.
Sonidos de la casa: Small Plastic 04 (palabra a palabra), Negative Notification 04 (golpe/bajada), Positive 05, Freehub Pitch Steps (bloques).

## Otras herramientas útiles
- **Zoom** (detecta cara; en Windows puede no tener detector → "Marcar a mano"). OJO: el zoom del plugin anima ESCALA con un null.
  Nuestra regla es zoom por **eje Z con cámara emparentada a null**; usar el del plugin solo si el editor lo pide.
- **Transición en un corte** (solo posición, 240/420 px), Flash, Glitch, Bloques.
- **Curvas de velocidad** tipo Flow ("Fast - Slow" por defecto).
- **Motions** con huecos de B-roll; **Organizar capas**; **Limpiar caché**.
- Presets .ffx copiados a `Documentos\Adobe\After Effects 2026\User Presets` (y 2027): GlassEffect, Liquid Glass Preset Pedro,
  Sombra paralela para textos blancos sutil, LineAnimation_*, WorldAnimation_*, Viñeta con desenfoques, etc.

## Fuera de After
`06_HERRAMIENTAS/scripts/transcribir.py` usa el mismo motor para transcribir un video entero (txt + SRT palabra + SRT bloques + JSON).
