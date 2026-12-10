# Diagramación de subtítulos · catálogo de variantes

Fuente: medición capa por capa de los **298 bloques** de subtítulos de los 4 editables de la semana 01
(posición real en pantalla, tamaño efectivo = cuerpo × escala de capa y padres, color, si va detrás del roto).
Medidas completas: `DIAGRAMACION_EJEMPLOS/medidas_todos_los_bloques.txt`. Imágenes: `DIAGRAMACION_EJEMPLOS/*.png`.
Script para volver a medir cualquier .aep: `06_HERRAMIENTAS/scripts/ae_dump_textos.jsx`.

## 0. Números clave (medidos)
| | 001 Tres cafés | 002 Disciplina | 003 Análisis | 004 Bien para tu edad |
|---|---|---|---|---|
| Bloques | 83 | 89 | 65 | 61 |
| Una sola línea a tamaño base | 59 % | 76 % | 75 % | 57 % |
| Una línea grande (énfasis) | 19 % | 3 % | 3 % | 13 % |
| Compuestos (2+ capas) | 22 % | 20 % | 22 % | 30 % |
| Tamaño base | 80 px Medium | 88 px **Bold** | 80 px Medium | **90 px Medium** |
| Altura de la línea base (centro) | y≈1010 | y≈1167 | y≈1490 (pantalla dividida) / 1130 | y≈1169 |
| Grande ÷ pequeño (mediana · máx.) | 2,3 · 7,9 | 2,0 · 6,9 | 2,2 · 10,6 | 2,4 · 7,2 |
| Hueco vertical entre líneas (mediana) | 4 px | 0 px | −14 px | −4 px |
| Bloques detrás de Gabriel (roto) | 4 | 3 | 2 | 1 |
| Bloques con texto negro | 12 | 4 | 2 | 7 |
| Duración de una línea (mediana) | 0,63 s | 0,77 s | 0,70 s | 0,53 s |
| Palabras por línea (mediana · máx.) | 2 · 4 | 2 · 4 | 3 · 4 | 2 · 6 |

Conclusiones:
- **Base: 90 px Medium** (el 004, el más reciente, coincide con el panel del editor). Todo el reel en un mismo peso:
  o todo Medium o todo Bold (el 002 es entero Bold 88). Nunca mezclar pesos para marcar énfasis: el énfasis es **tamaño**.
- El reel va casi siempre en **una línea de 2 palabras** (máx. 4), cambiando cada ~0,5–0,8 s.
- Más o menos **1 de cada 4–5 bloques es compuesto**, y es ahí donde está la "diagramación".
- Las líneas de un bloque compuesto **se tocan o se pisan** (hueco 0 a −15 px): interlineado muy apretado,
  la línea pequeña apoya su base sobre la parte alta de la grande. Nunca huecos de aire entre líneas.
- La palabra grande es **2–2,5× la base** (≈180–220 px); las cifras **4–8×** (≈350–600 px).
- Centrado horizontal salvo las variantes alineadas (V4, V6, V7, V11). Ancho máx. medido ≈980 px.

## 1. Variantes (con ejemplos reales)

**V1 · Línea simple** (el 60–75 % del reel)
Una capa, 1–4 palabras, tamaño base, centrada a la altura del pecho. "tres cafés para poder" · "es que el médico".

**V2 · Palabra de énfasis sola**
Una capa a 1,5–2× base, centrada. "estancado", "muy común", "cero mejoras". En plenos: "NO" a 413 px.

**V3 · Pequeño arriba + GRANDE abajo** (la más usada)
Enlace a tamaño base (o 0,6–0,9×) encima; palabra clave 1,6–2,6× debajo, tocándose.
Alineación: centrados, o **el pequeño alineado al borde izquierdo de la grande**.
"algo que es / **normal**" · "este domingo / **6PM**" · "cuando en realidad / **todo eso**" · "a tu cuerpo / **lo que necesita**" · "totalmente / **gratis**".

**V4 · GRANDE arriba + pequeño abajo**
"**la barriga** / te sigue creciendo" · "**disciplina** / le sobra" (pequeño a la derecha, desplazado) ·
"**regístrate** / para mi masterclass" (pequeño muy pequeño, 0,3×, pegado a la derecha) · "**Todos** / vamos a envejecer".

**V5 · Sándwich: pequeño / GRANDE / pequeño**
"si a los / **40 años** / tú necesitas" (el de arriba pequeño y a la derecha) · "completamente / **gratis** / para las primeras" ·
"El domingo / **6PM** / hora de Miami" · "algo que es / **normal** / para tu edad?" · "pero tu metabolismo / **dicta** / cómo tú envejeces".
**Regla del editor (056, para todos):** los pequeños contra **bordes opuestos** de la grande, en cualquiera de las dos diagonales: arriba-izquierda / abajo-derecha, o arriba-derecha / abajo-izquierda como el V6 («y tener / MÁS ENERGÍA / y motivación»); la puntuación ¿ ? cuelga fuera del borde. Medido en «¿cuántas / **HORAS** / duermes al día?»: 85 % / 240 % / 85 %; HORAS 202–888, «¿cuántas» 150–438 (la «c» en el borde de la H), «duermes al día?» 414–912 (la «?» sale 23 px); base de arriba 14 px sobre el tope de HORAS (ahora se pide 3–6 px: caso 3.16, 052), ascendentes de abajo 8 px bajo su base. Nunca las tres centradas.

**V6 · Diagonal (Z)**
El pequeño de arriba se alinea al **final** de la grande (derecha) y el de abajo al **inicio** (izquierda).
"y tener / **más energía** / y motivación" · "pero su cuerpo / **muy disciplinado** / no lo reflejaba".

**V7 · Cifra + unidad incrustada**
Cifra 4–8× base; la unidad pequeña **se mete dentro de la cifra**, abajo a la derecha, pisándola; a veces otra palabra arriba a la izquierda.
"tengo / **45** / años" · "de más de / **40** / años / con los que hablo" · "Si tú te puedes sentir / **15** / años más joven".
Las cifras **cuentan** (contador de 0→40, 12→15) mientras entran.

**V8 · Enlaces espaciados encima**
Palabras pequeñas de enlace repartidas a lo ancho por encima de la grande: "de   lo   que / **tú crees**".

**V9 · Tamaños decrecientes / base caída**
En una frase-pregunta, las últimas palabras más pequeñas y un poco más abajo: "¿Y qué crees que me *respondió*?".

**V10 · Palabra a palabra grande (ritmo)**
Un bloque por palabra a ~160 px que se reemplaza cada 0,1–0,6 s: "lo / mismo / que / te / tiene / así / estancado".
Se usa en plenos (texto negro sobre blanco) en "A cámara".

**V11 · Lista con viñetas**
54–72 px, alineada a la izquierda (x≈180–300), viñetas "•" o línea vertical, entra línea a línea, emparentada a un null.
"• más cardio • menos comida • más dieta keto • más ayuno" · "¿Duermes bien? / ¿Amaneces con energía? / …".

**V12 · Texto detrás de Gabriel (roto)**
Palabra o cifra enorme (230–600 px) en la zona alta, y≈200–700, detrás de cabeza/hombros: "aguanta", "sacrifícate", "dicta", "200", "óptimo".
En el 002 también **sobre su B-roll** ("entrenando" en el gym, "bien" en la parrilla) → válido para POV. 1–4 por reel, en los picos.

**V13 · Texto que enmarca una imagen**
Título arriba (y≈240–390) + remate abajo (y≈1550–1700) alrededor de una foto/gráfico centrado:
"mira mi cliente David / [foto] / empresario 54 años" · "Perdió 25 libras **de grasa** / [foto] / y tiene una energía **increíble**".
El de abajo suele ser V3 (pequeño + grande).

**V14 · Cifra gigante de fondo** (plantilla `PL_CIFRA_GIGANTE_FONDO`): cifra al 40 % de opacidad + frase encima. Solo "A cámara".

**V15 · Contraste a dos columnas**: "tienes más energía" (izquierda) frente a "o menos energía" (derecha).

## 2. Color y fondo
- Blanco sobre vídeo/B-roll. **Negro** solo sobre fondos blancos o claros (plenos, collage, tarjeta).
- Sin trazo ni caja. Sombra muy sutil si el fondo es claro.

## 3. Elegir variante (orden de decisión)
1. ¿El bloque tiene cifra/hora/edad? → V7 (o V5 si va con "este domingo… hora de…").
2. ¿Hay una palabra clave clara? → V3 si la clave va al final de la frase, V4 si va al principio, V5/V6 si hay enlace a ambos lados.
3. ¿Enumera cosas? → V11.
4. ¿Es el pico emocional del reel (1–4 por reel) y hay roto/B-roll de Gabriel? → V12.
5. Si no → V1 (y de vez en cuando V2).
Proporción objetivo: ~70 % V1, ~25 % compuestos, ~5 % V2/V12.

## 4. POV (reels 052–056)
Válidas: V1–V9, V11, V12 (sobre su B-roll), V15. **No**: V10 en pleno, V13 sobre fondo blanco, V14 (cortan el B-roll).
