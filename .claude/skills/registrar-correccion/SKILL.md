---
name: registrar-correccion
description: Guarda una corrección del editor como regla permanente (CORRECCIONES.md + skill/agente afectado + estilo). Usar SIEMPRE que el editor corrija, rechace, pida cambiar algo o diga "no me gusta", "así no", "siempre", "nunca" sobre un reel de Gabriel.
---
# Registrar una corrección

1. Entiende la corrección y conviértela en **una regla general en una línea** (no "cambia esto aquí", sino "en X, siempre/nunca Y").
   Si es ambigua si aplica solo a este reel o a todos, pregunta.
2. Añádela arriba de la lista en `00_SISTEMA/CORRECCIONES.md`:
   `- AAAA-MM-DD · [reel o GENERAL] · [agente/skill] · REGLA — por qué.`
   Si contradice una regla anterior, reemplaza la vieja (no dejes las dos).
3. Si es GENERAL, edita también donde vive esa regla: `.claude/skills/<skill>/SKILL.md`, `.claude/agents/<agente>.md` y
   `00_SISTEMA/CONOCIMIENTO/ESTILO_GABRIEL.md`.
4. Anótala en la ficha del reel (`00_SISTEMA/BITACORA/…`, sección Correcciones).
5. Aplica el cambio en el reel y confirma al editor en una línea: "Guardado: <regla>".
