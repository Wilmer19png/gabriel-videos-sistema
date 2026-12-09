# Sistema de edición de reels · Gabriel Fernández (Impact Protocol)

Sistema multiagente con Claude Code para editar los reels de Gabriel en **Premiere Pro** y **After Effects**: un **Director** que reparte, revisa y aprende de cada corrección del editor, y agentes por rol (transcripción, corte, B-roll, iconos, motion, revisión de textos).

Este repositorio guarda el **sistema**: instrucciones, agentes, skills, reglas aprendidas, guías, fichas de cada reel, scripts e iconos. El material pesado (vídeo, audio, proyectos de Adobe, instalador del plugin GF) se copia aparte.

## Empezar
| Si quieres… | Lee |
|---|---|
| Instalar todo en un PC nuevo (programas, MCP, plugin, conectores) | [`00_SISTEMA/INSTALACION_PC_NUEVO.md`](00_SISTEMA/INSTALACION_PC_NUEVO.md) |
| Entender cómo trabaja la cadena (Director → roles → aprendizaje) | [`00_SISTEMA/FLUJO_DE_TRABAJO.md`](00_SISTEMA/FLUJO_DE_TRABAJO.md) |
| Las instrucciones que lee el Director | [`CLAUDE.md`](CLAUDE.md) |
| Las reglas que el editor ya corrigió | [`00_SISTEMA/CORRECCIONES.md`](00_SISTEMA/CORRECCIONES.md) |
| Diagramar subtítulos sin errores | [`00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md`](00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md) y la guía visual (`ARTIFACT_DIAGRAMACION/index.html`) |

Instalación rápida (después de copiar el material pesado):
```powershell
powershell -ExecutionPolicy Bypass -File .\06_HERRAMIENTAS\setup\instalar_sistema.ps1
```

## Estructura
```
CLAUDE.md                 instrucciones del Director
.claude/agents/           transcriptor · cortador · curador-broll · montajista-motion
.claude/skills/           gabriel-subtitulos · gabriel-motion-ae · gabriel-organizacion · registrar-correccion
00_SISTEMA/               CORRECCIONES, CONOCIMIENTO (estilo, ADN, guías), BITACORA (ficha por reel), instalación y flujo
01_MATERIAL_ENTRANTE/     bandeja del material crudo            (no va en Git)
02_PRODUCCION/            un reel por carpeta NNN_TIPO_SLUG      (no va en Git)
03_RECURSOS_GABRIEL/      fotos, B-roll, documentos              (no va en Git)
04_PLANTILLAS/            ICONOS y GRAFICOS_GLASS en Git; plantillas .aep aparte
05_REFERENCIAS/           reels de referencia                    (no va en Git)
06_HERRAMIENTAS/          scripts, setup y el plugin GF (el instalador pesado va aparte)
```
