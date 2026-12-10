# Aprendizaje de diagramación de textos (antes → después del editor)

Registro del **Revisor de diagramación**: por reel y bloque, qué tenía la v1 (ANTES), qué hizo el editor (DESPUÉS),
la regla que se deduce y si el editor la confirmó. Las reglas confirmadas se suben a `CORRECCIONES.md`,
`.claude/skills/gabriel-subtitulos/SKILL.md`, `DIAGRAMACION_SUBTITULOS.md` y `ESTILO_GABRIEL.md` §4.

Estados: ☐ pendiente de confirmar · ☑ confirmada (general / tipo de frase / solo este reel) · ✗ descartada.

Fuentes del ANTES: `subs_056.json` (diagramación generada) y la copia `REVISION_TEXTOS/056_ANTES_correccion-editor.aep`
(ojo: el .aep ANTES ya puede llevar aplicado `apilar_remate.jsx`; si difiere del JSON, manda el .aep).

## Reglas ya aprendidas antes de este registro
- ☑ General · 056 «mantener tu cortisol / **bajo control.**» — alargar la de arriba hasta el final del remate y apilar el remate debajo a ≈148 px (≈1,6×), mismo ancho, línea base ≈0,70 × tamaño del remate. Script `06_HERRAMIENTAS/scripts/apilar_remate.jsx` (tope 200 px centrado en remates muy cortos: ☐ pendiente de validar).

## 056 · SUEÑO Y CAFEÍNA
| Bloque | Antes (v1) | Después (editor) | Regla deducida | Estado |
|---|---|---|---|---|
| 2 · V5 «¿cuántas / HORAS / duermes al día?» (0,79–2,57 s) | 3 líneas centradas en x 540: «¿cuántas» 85 % (≈76 px) y 980 · HORAS 240 % (≈216 px) y 1160 · «duermes al día?» 85 % y 1250 | Medido en After (proyecto abierto, sin guardar todavía): tamaños e in/out iguales (85 % / 240 % / 85 %; 0,80–2,567). HORAS sigue en x 540, caja 202–888. «¿cuántas» movida a x 293, y 987 (+7): caja 150–438; la «¿» cuelga ≈50 px a la izquierda y la «c» cae en el borde de la H. La línea base queda 14 px por encima del tope de las mayúsculas de HORAS (antes 21). «duermes al día?» movida a x 663, y 1226 (−24): caja 414–912; la «?» sobresale ≈23 px a la derecha y «día» acaba en el borde de la S. El tope de las ascendentes queda 8 px bajo la base de HORAS (antes ≈31). Capas centradas movidas a mano | V5 en diagonal: el enlace de arriba alineado a la izquierda con la palabra grande y el de abajo a la derecha, con la puntuación (¿ ?) colgando fuera de la caja. Huecos de ≈8–14 px con la grande | ☑ confirmada · GENERAL («Regla para todos») · registrada en CORRECCIONES, skill, agente montajista, catálogo V5, ESTILO §4 y ficha |
| 7+8 «¿Cuántos cafés tomas / al día?» | Dos bloques separados | Apilado (regla del remate) y la línea de arriba con **degradado**: máscara rectangular en modo Sumar que acaba ≈7 px sobre la línea base de la capa (vértices y −143 → −7), calado 18 px. Las letras se desvanecen por abajo, donde entra el remate grande | Degradado opcional (el editor lo usa a veces) en la línea de arriba de un apilado: máscara Sumar hasta ≈−7 px de la línea base, calado 18 px | ☑ confirmada (la registró el Director en CORRECCIONES, skill, ESTILO §4 y ficha) |
| 7+8 (mismo bloque) | Remate al tope de 200 px, centrado | «al día?» alineada a la DERECHA con la de arriba: x 709, borde derecho ≈971 frente a 956 de la de arriba (la «?» sobresale) | Si el remate llega al tope de 200 px, va alineado a la derecha con la línea de arriba, no centrado; la puntuación puede sobresalir | ☑ confirmada (la registró el Director) |
| 11+12 «entre las 8 / de la mañana» (13,30–15,10) | Dos bloques; «de la mañana» sola y centrada | Unidos en un bloque. «8» en capa propia a 332 px, a la derecha (pos 782,1181), entra en 13,83. «entre las» a 90 px (pos 583,1102), alargada de 13,30 a 15,10. «de la mañana» a 90 px (pos 476,1169). Las dos pequeñas acaban en el mismo borde derecho x≈727, pegadas al 8, con 66 px entre líneas base. La base del 8 coincide con la de abajo y el 8 sobresale por arriba | Hora/cifra con enlace partido: se unen los bloques; la cifra grande (≈3,7×) va a la derecha y las dos líneas pequeñas, alineadas a la derecha contra ella, se apilan a 90 px; la base de la cifra coincide con la de la línea de abajo. Igual en «y las 2 / de la tarde» | ☑ confirmada (la registró el Director) |
| «yo evito / la cafeína a toda costa.» (16,87–20,07) | Dos bloques separados | Unidos en un bloque. Arriba, en **una sola capa con tamaños mixtos**: «yo» pequeño + «evito» grande (pos 670,1147). Debajo, «la cafeína a toda costa.» al 90 % (pos 561,1216). En la captura, el borde derecho de «evito» coincide con el de «costa» (el punto sobresale) y los dos están en caja. Medido (Director): «yo» 90 px y «evito» 201 px (≈2,2×) en la misma capa | Frase partida «sujeto + verbo clave / complemento»: se une; el verbo clave se agranda dentro de la misma capa que su enlace, y el complemento va debajo, más pequeño, en caja con la de arriba | ☑ confirmada (la registró el Director) |
| Tarjeta «Mi ventana de café» (bajo el mismo bloque) | Tarjeta glass suelta, a la derecha | Tarjeta ensanchada a 740 px (x 182–922), con los bordes alineados al texto del bloque y ≈25–30 px por debajo | Gráfico que acompaña a un bloque: en caja con él (mismo ancho, bordes alineados, ≈25–30 px debajo). Se ensancha la tarjeta, no se escala el texto | ☑ confirmada (la registró el Director) |

## Lecciones generales del editor (vía Director, 2026-12-07) — ya registradas por el Director en CORRECCIONES, skill y ESTILO §4
| Lección | Ejemplo | Regla | Estado |
|---|---|---|---|
| Interlineado | «puede optimizar su / METABOLISMO» (`FORMATO_EJEMPLOS/ref_interlineado_pegado_metabolismo.png`) | Interlineado **siempre apretado**, nunca aire entre líneas; si la de abajo es más grande, la pequeña de arriba se apoya casi tocando su altura de mayúsculas. Funde las líneas como la máscara de degradado, sin necesitar la máscara | ☑ confirmada · GENERAL |
| Palabra en el hueco | «de más de / 50 **años**», «años» metido en el hueco del 50 (`FORMATO_EJEMPLOS/ref_palabra_en_hueco_50_anos.png`) | Cuando haga falta: si una palabra o cifra gigante deja un vacío, se mete ahí una palabra corta del bloque, pequeña y pegada (amplía el V7) | ☑ confirmada · GENERAL (opcional) |
| V5: las dos diagonales | «y tener / MÁS ENERGÍA / y motivación» | Amplía la regla del bloque 2: los pequeños van contra **bordes opuestos** de la grande en cualquiera de las dos diagonales, casi tocándola y nunca centrados. Corregido en mis entradas de CORRECCIONES, skill, ESTILO, agente y catálogo | ☑ confirmada · GENERAL |
| Gráfico de balanza 056 (~0:54) | «+ Entreno / + Energía mental / + Energía física», barra roja DEMANDA + barra azul | **Rechazado («horrible»).** Errores de diagramación: la lista va apretada encima del brazo de la balanza y la barra azul no lleva etiqueta. Toda barra lleva su etiqueta, y las listas no van montadas sobre el gráfico | ✗ rechazado por el editor → error a no repetir |

## Modelos aprobados por el editor (así SÍ se hace)
- **005 · 0:12 «de mucho / ESTRÉS / prolongado»** — «me parece genial, la animación del punto y todo». Detalle: `REF_005_ESTRES_ICONO_PUNTO.md` · imagen `FORMATO_EJEMPLOS/ref_estres_icono_punto_linea.png`.
  - **Texto:** V5 en diagonal con interlineado pegado: «de mucho» pequeña arriba a la izquierda, «ESTRÉS» gigante (≈2,3× la pequeña), «prolongado» pequeña abajo a la derecha; la grande muerde las otras dos.
  - **Icono que juega con la letra:** baldosa glass blanca de ≈150 px con icono negro, posada sobre la tilde de la «É»; la tilde cruza la esquina de la baldosa.
  - **Línea y punto:** línea fina que entra desde el borde izquierdo a la altura de la línea de abajo y acaba en un punto justo antes de «prolongado»; se dibuja en ≈0,33 s, después de que entra el texto.
  - Confirma las reglas V5 en diagonal e interlineado pegado (☑), y añade dos recursos opcionales: icono glass sobre un detalle de la letra y línea + punto que lleva al remate.
- **Palabra clave en color de marca** — «estaba “bien”»: «bien» y sus comillas tipográficas en **ámbar de Gabriel (≈#F5A800, falta medir el exacto)**, el resto en blanco, porque se dice con ironía.
  - Uso: **una sola palabra por bloque** y solo en momentos clave (ironía, giro, palabra que cambia el sentido). No es un énfasis de todos los bloques: el énfasis normal sigue siendo el tamaño.
  - ☑ le gusta al editor (recurso opcional) · ☐ falta medir el ámbar exacto.

## Estudio de referencias (2026-12-07)
- Guía completa: `GUIA_DIAGRAMACION_REFERENCIAS.md` (posición, tamaños, interlineado, tipos de bloque, puntuación, animación, lista de comprobación de 15 puntos). Frames en `05_REFERENCIAS/ESTUDIO_DIAGRAMACION/` (001–004 por bloque medido; 005 y 059 por cambio de texto).

## 052 · MENTIRA MÁS GRANDE (vía Director, 2026-12-10)
- ☑ **Caso 3.16 «Pequeña de arriba flotando»**: una pequeña ENCIMA de una grande lleva su base a **3–6 px** de las mayúsculas, casi tocándolas, alineada al borde izquierdo de la grande y con el ¿ colgando. Ejemplo: «¿Cuál es la / MENTIRA MÁS GRANDE / del fitness?». **Sustituye a los 8–14 px** (y a los 14 px que medí en el bloque 2 del 056). Lo registró el Director en REGLAS_DIAGRAMACION_CASOS §1, §3.4 y §3.16.
- ☑ Resuelto por el Director (2026-12-10): mis entradas V5 antiguas todavía dicen 14 px / 8–14 px en `CORRECCIONES.md` (V5 del 2026-12-07), en el skill `gabriel-subtitulos` y en `ESTILO_GABRIEL.md` («base de la de arriba ≈14 px»), y también en `DIAGRAMACION_SUBTITULOS.md` §V5. Hay que pasarlas a 3–6 px; se lo comuniqué al Director.
- ☑ **Caso 3.17 «Pequeña encima de una franja»**: si la grande va dentro de una franja #FDD400, la pequeña se mide desde el **borde de la franja**, no desde las mayúsculas. Su base y sus descendentes quedan **4–6 px por encima del borde superior**, sin tocarlo; con la pequeña de abajo pasa lo mismo respecto al borde inferior. Lo registró el Director en REGLAS_DIAGRAMACION_CASOS §3.17 y en la guía visual.
