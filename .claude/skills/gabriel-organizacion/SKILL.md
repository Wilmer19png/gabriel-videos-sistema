---
name: gabriel-organizacion
description: Convenciones de nombres y orden de carpetas para los reels de Gabriel en disco, Premiere (bins) y After Effects (carpetas y comps). Usar al crear un reel, un proyecto, bins o comps, o al ordenar material.
---
# Organización

## Disco
- Material nuevo llega a `01_MATERIAL_ENTRANTE/NNN_REEL_SLUG/NNN_REEL_SLUG_TOMA-N.MOV`.
- Al empezar, el reel se mueve a `02_PRODUCCION/NNN_TIPO_SLUG/` (TIPO = CAMARA | POV | MOTIVACIONAL) con:
  `01_BRUTOS · 02_TRANSCRIPCION · 03_RECURSOS/{BROLL,GRAFICOS,SFX,ICONOS} · 04_PROYECTOS/{PR,AE,AE/ROTO} · 05_EXPORTS`.
- Ficha `00_SISTEMA/BITACORA/NNN_SLUG.md` (tipo, estado de cada agente, decisiones, correcciones recibidas).
- Nombres en MAYÚSCULAS, guiones entre palabras, sin tildes ni ñ en nombres de archivo (rutas seguras para Python/After).
- Versiones: `_v1`, `_v2`… nunca "final", "final2".

## Premiere (`Project/Gabriel Videos.prproj`)
Bins raíz:
`00_SECUENCIAS_MAESTRAS · 01_REELS (un bin por reel NNN_SLUG con 01_BRUTOS, 02_SECUENCIAS, 03_AUDIO, 04_BROLL) · 02_RECURSOS_GABRIEL · 03_MUSICA · 04_SFX · 05_GRAFICOS · 99_ARCHIVO`.
Secuencias: `NNN_SLUG_CORTES`, `NNN_SLUG_BASE+MUSICA`.
- `NNN_SLUG_v1` (v2, v3…): secuencia de entrega con la comp `NNN_SLUG_FINAL` de After por **Dynamic Link** en V1 y el audio de `_CORTES` en A1; bin `04_AE_DYNAMIC-LINK`. El export sale de aquí.

## After Effects (un .aep por reel)
Carpetas: `00_COMP_FINAL · 01_COMPS · 02_PRECOMPS · 03_PLANTILLAS · 04_FOOTAGE/{A-ROLL,B-ROLL,ROTO} · 05_GRAFICOS · 06_AUDIO/{SFX,MUSICA} · 99_SOLIDOS`.
- Comp final: `NNN_SLUG_FINAL` (1080×1920, 30 fps).
- Precomps: `PRE · <qué es>`; plantillas `PL_…`; capas con prefijo de tipo: `TXT ·`, `CAM ·`, `CTRL ·`, `BROLL ·`, `GFX ·`, `SFX ·`, `ROTO ·`.
- Orden de capas cronológico de abajo arriba (herramienta "Organizar capas" del plugin), cámara y controles arriba.
- Colores de etiqueta: A-roll azul, B-roll verde, texto amarillo, gráficos morado, controles/cámara rojo.
- **Resolución de trabajo:** secuencias de Premiere y comps de After SIEMPRE a 1080×1920, aunque la toma sea 4K (se escala dentro). Nunca comps 4K.
