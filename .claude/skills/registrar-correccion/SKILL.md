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
6. **Correcciones de texto en pantalla → caso de diagramación.** Si la corrección toca un subtítulo o un bloque de texto (cómo se parte la frase, tamaños, espacios, alineación, largo de las frases) y es un caso especial o una forma nueva de diagramar:
   - añádelo en `00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md` §3 como caso nuevo numerado: cuándo pasa, qué hacer y un ejemplo MAL / BIEN con la frase real;
   - añádelo en la guía visual `00_SISTEMA/CONOCIMIENTO/ARTIFACT_DIAGRAMACION/index.html` (array `CASES`: `mal`, `bien`, `h`) y republícala con `publish_files` sobre el slug `93fbb009-ab78-4b99-9031-288cddbf2139`;
   - si cambia una medida o el criterio de largo de las frases, actualiza también la chuleta §1 o el §2;
   - avisa al chat 05 · REVISIÓN DE TEXTOS (SendMessage) de que hay un caso nuevo;
   - si ya existe un caso parecido, amplíalo en vez de duplicarlo.
7. Sube los cambios a GitHub (`git add -A; git commit -m "Regla: …"; git push`) SOLO si `gh api user --jq .login` devuelve `Wilmer19png`. En cualquier otro PC, la regla se queda guardada en local y no se hace commit ni push.
8. **Correcciones de gráficos:** si la corrección toca un gráfico (lista, medidor, esquema, emoji, tarjeta) y deja una forma nueva o un error típico, añádela a `00_SISTEMA/CONOCIMIENTO/GUIA_GRAFICOS.md` (§2 catálogo o §3 errores) y a la guía visual `ARTIFACT_GRAFICOS/index.html` (array `CARDS`), y republícala sobre el slug `2d03c6ba-1125-47b2-afb7-2af02377adeb`.
