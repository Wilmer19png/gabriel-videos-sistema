# Guía de diagramación · lo que hacen los reels de referencia

Hecha por **05 · REVISIÓN DE TEXTOS** el 2026-12-07, a pedido del editor tras rechazar el 056 v2.
**Para quién:** 04 · MOTION (rehacer la diagramación del 056) y cualquier reel nuevo.
**Orden de autoridad:** `CORRECCIONES.md` > esta guía > `DIAGRAMACION_SUBTITULOS.md` (catálogo V1–V15).

## Fuentes y cómo leer las citas
| Reel | Qué es | Frames |
|---|---|---|
| 001 Tres cafés · 002 Disciplina · 003 Análisis · 004 Bien para tu edad | Editables de la semana 01, A cámara | Un frame por bloque de subtítulo (tiempos del volcado `DIAGRAMACION_EJEMPLOS/medidas_todos_los_bloques.txt`, al final de la entrada) |
| 005 Mi historia 32 | Reel del editor, A cámara | Un frame por cambio de texto (4 fps + detección de texto blanco) |
| 059 Alcohol y estar fuerte | Referencia externa, **POV** | Igual que el 005 |

- Todo está en `05_REFERENCIAS/ESTUDIO_DIAGRAMACION/<reel>/`.
- Cada carpeta tiene hojas de contacto `_HOJA_<reel>_NN.jpg` de 24 frames. Llevan dos guías: la línea **cian** en y = 1100 y la **roja** en y = 1700, que es el límite de la interfaz de Instagram.
- Cita `001_b013` = archivo `001/001_b013_t…jpg`. Cita `005_c061` = archivo `005/005_c061_t…jpg`.
- Las medidas en px son del cuadro de 1080 × 1920 (tamaño efectivo = cuerpo × escala).
- En el 005 y el 059 los frames no tienen medidas: allí solo vale lo que se ve.

---

## 1. Posición en el cuadro

**Zona vertical**
- **El texto va en el pecho de Gabriel, nunca en la cara.** Su borde de arriba queda más o menos una cabeza por debajo de la barbilla.
- Centro de la línea simple (mediana de cada reel):
  - de pie, plano medio: y ≈ 1010 en el 001 y y ≈ 1166–1169 en el 002 y el 004;
  - sentado o con pantalla dividida: y ≈ 1490 en el 003 (`003_b008`, `003_b010`).
- La altura sigue al cuerpo. Si Gabriel está más lejos o más abajo, el texto baja con su pecho.
  - En el POV 059 va en el pecho aunque él esté a 3 m: `059_c097`, `059_c107`.
  - **No es una Y fija para todo el reel.**
- **Dentro de un mismo plano la altura no salta.** Los bloques seguidos comparten la línea base: ver la secuencia de la hoja `005/_HOJA_005_05`.
- **Nada por debajo de y = 1700.** En 298 bloques solo 2 capas pasan de ahí, en plenos.

**Zona alta (y ≈ 200–700): solo para el texto detrás del roto**
- Palabra o cifra enorme detrás de la cabeza o los hombros: «aguanta» `001_b019`, «sacrifícate» `001_b020`, «200» `001_b076`, «comiendo / bien» `002_b002`.
- Son 1–4 por reel y solo en los picos.

**Márgenes horizontales**
- Las líneas simples van de x ≈ 160 a x ≈ 920 (percentiles 10 y 90). Ancho máximo ≈ 980 px.
- Margen mínimo real ≈ 50 px. Solo «sacrifícate» `001_b020` sangra a propósito, porque va detrás del roto.
- El bloque se centra en el cuadro, **o** se centra sobre el cuerpo cuando Gabriel está a un lado del plano: `001_b001`, `001_b007` y `001_b021`, a la izquierda sobre su pecho.

## 2. Tamaños relativos
- **Línea simple: 80–90 px.** En el 004, 90 px Medium. Todo el reel va en un solo peso; el 002 es entero Bold 88.
- **Pequeña / grande en un compuesto:** mediana ×2,2 (p25 ×1,7 · p75 ×2,9).
  - «con muchos / **hombres**» 90 / 161 `004_b002`
  - «totalmente / **gratis**» 90 / 218 `004_b048`
  - «no te sirve estar / **normal**» 90 / 258 `004_b034`
  - «la barriga / te sigue creciendo» 181 / 80 `001_b007`
- **Cifras: ×4,5–5,5 la base.** «40» 477 px `004_b003`, «15» 434 px `004_b042`, «45» 393 px `001_b013`.
  - La unidad dentro de la cifra va a 84–103 px.
- **Pequeña de enlace muy pequeña** (55–66 px), solo como apunte junto a una grande: «si a los» 55 px `001_b001`, «con los que hablo» 66 px `004_b003`.
- **El énfasis es tamaño, no peso.**
  - El color ámbar es un recurso aparte, una palabra en momentos clave: «estaba “bien”» `005_c061`, «DIFERENTE» `005_c098`.

## 3. Interlineado (lo que más se rompe)
- **Las líneas de un bloque se tocan o se pisan.** Hueco entre cajas: mediana −3 px (p25 −25 · p75 +17).
  - «Todos / vamos a envejecer»: 8 px `001_b070`.
  - «totalmente / gratis»: −6 px `004_b048`.
  - «no te sirve estar / normal»: −21 px, la grande muerde la pequeña `004_b034`.
- Si la de abajo es más grande, **la pequeña de arriba se apoya casi tocando su altura de mayúsculas**: `004_b002`, `001_b021`, `059_c097`, `059_c107`.
- Si la de arriba es grande, la pequeña de abajo va **metida bajo sus letras**: «la barriga / te sigue creciendo» `001_b007`, «Todos / vamos a envejecer» `001_b070`.
- **Nunca hay aire entre líneas.** Si se ve fondo entre las dos líneas, está mal.

## 4. Cómo se trata cada tipo de bloque

**4.1 Frase normal (V1, ~70 % del reel)**
- Una línea de 2 palabras (máx. 4) a 80–90 px, centrada en el pecho.
- Cambia cada ~0,77 s (mediana; p90 1,8 s).
- Ejemplos: «tres cafés para poder» `001_b002`, «que tu cuerpo realmente» `003_b008`, toda la hoja `005/_HOJA_005_05`.
- No se mete tipografía grande en cada bloque: el reel respira con V1.

**4.2 Remate (la frase se parte y la segunda parte remata)**
- La línea de arriba **se queda** y el remate entra debajo, **más grande**, al ancho del bloque. Es la regla «alargar la de arriba y apilar» de CORRECCIONES.
- Se ve claro en el POV 059:
  - «tiempo con mi papá / **como quisiera**» `059_c097`;
  - «yo me los disfruto / **los atesoro**» `059_c107`;
  - «entonces disfrutamos / **sin culpa**» `059_c111`;
  - «pero yo estaba / **preparado**» `059_c114`.
- Editables: «cuando en realidad / **todo eso**» `001_b021`, «a tu cuerpo / **lo que necesita**» `001_b051`.

**4.3 Palabra clave con enlaces (V3 / V4 / V5)**
- **V3**, pequeña arriba y grande abajo: `004_b002`, `004_b041`, `004_b048`.
  - En los editables la pequeña suele ir centrada **dentro del ancho de la grande**.
  - Con la regla del editor, se puede alinear a su borde izquierdo o derecho, nunca más ancha que la grande.
- **V4**, grande arriba y pequeña abajo pegada: `001_b007`, `001_b070`, `004_b006`.
- **V5**, pequeña / GRANDE / pequeña: **en diagonal, contra bordes opuestos de la grande, nunca las tres centradas** (regla confirmada por el editor). Valen las dos diagonales:
  - «si a los» arriba a la derecha / «40 años» / «tú necesitas» `001_b001`;
  - «si tú vives» / **estresado** / «por…» abajo a la izquierda `001_b041`;
  - «pero su cuerpo» arriba a la izquierda / **muy disciplinado** / «no lo reflejaba» abajo a la derecha `001_b054`.
- **V8**, enlaces repartidos por encima de la grande: «de lo que / **tú crees**» `004_b009`, «tu cuerpo … fabrica / **más cortisol**» `001_b042`.

**4.4 Cifra**
- La cifra va **gigante (×4,5–5,5)** y en su propio bloque.
- La unidad («años») **se mete dentro o pegada a la cifra**, abajo a la derecha: «tengo / **45** / años» `001_b013`, «de más de / **40** años» `004_b003`, «**15** años» `004_b042`.
- Con hora o cantidad: «este domingo / **6PM** / hora de la Florida» `004_b044`.
- En el 005, la unidad va en una **pastilla** junto a la cifra («**32** años» `005_c004`). Antes la cifra **cuenta** 14 → 28 → 32 en un fantasma semitransparente (`005_c001`–`c003`).
- Cuando el texto va contra la cifra (regla del editor en el 056 «entre las **8** / de la mañana»):
  - el texto va a 90 px, alineado contra la cifra;
  - la base es común y la caja queda cerrada.
- **Contraejemplo:** `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/MAL_056_6horas_diagramacion_coma.png`. Tiene:
  - la cifra suelta a la izquierda;
  - la línea de arriba suelta;
  - «horas,» montada sobre la cifra y con coma;
  - ninguna caja.

**4.5 Pregunta**
- Lleva **¿ ?**.
- Se diagrama como cualquier bloque, con una variante: **base caída / tamaños decrecientes** (V9) en la segunda línea: «¿tú te sientes / bien para tu edad?» `004_b019`.
- Las preguntas de entrada del POV van grandes, como un V3: «Oye / **Gabriel**» `059_c003`, «¿tú bebes / **alcohol?**» `059_c008`.
- En el 059 hay una variante con resaltador: la línea grande lleva detrás una **franja amarilla** que se dibuja con la palabra, y la última palabra cae pequeña a la derecha: «¿Y cómo haces / **para estar fuerte** / entonces?» `059_c016`. Es un recurso de esa referencia; para Gabriel, usar su ámbar y solo si el editor lo pide.
- Los signos cuelgan fuera de la caja (ver §5).

**4.6 Lista**
- **Editables:**
  - viñetas «•» a 54–72 px, alineadas a la izquierda, que entran línea a línea: «• más cardio • menos comida…» `002_b007`;
  - preguntas en lista: `004_b027`.
- **005 (versión nueva):** lista numerada.
  - Número en un círculo blanco o negro con una línea fina que entra desde el borde izquierdo, y texto a la derecha.
  - Aclaración pequeña entre paréntesis debajo: «**6** tomaba batidos / (de reemplazo de comida)» `005_c051`–`c052`.
- Una lista nunca va montada encima de un gráfico. Contraejemplo: la balanza del 056, rechazada por el editor.

**4.7 Texto detrás de Gabriel (roto) y sobre B-roll**
- **Roto:** zona alta, 230–600 px, solo en picos: `001_b019`, `001_b020`, `001_b076`, `002_b001`, `002_b002`, `004_b038`.
- **Sobre B-roll:** misma regla de pecho/centro, apartado del sujeto («eres / **disciplinado**» bajo el coche `002_b003`; «pero tú te sientes / **cansado**» `003_b003`).

## 5. Puntuación
De unas 400 capas medidas en los editables:
- **ninguna termina en coma;**
- **solo 1 termina en punto;**
- 10 terminan en «?».

Regla:
- **Nunca una coma final.** El punto final casi nunca; solo si el bloque cierra la idea (CORRECCIONES).
- **¿ ?** siempre en las preguntas, y **los signos cuelgan fuera de la caja**: la letra, no el signo, toca el borde. Lo mismo vale para «.» y «?» al final de un remate.
- **Comillas tipográficas “ ”** para la ironía: «“están bien” / para su edad» `004_b006`, «estaba “bien”» en ámbar `005_c061`.
- **Mayúsculas:** frases en minúscula, salvo el inicio de idea y los nombres. **TODO MAYÚSCULAS solo para la palabra de golpe:** «TODOS» `001_b070`, «NO / RESPONDÍA» `005_c057`, «DIFERENTE» `005_c098`.
- Los paréntesis «( … )» solo en aclaraciones pequeñas: `005_c052`.

## 6. Cómo entran las animaciones
- **Palabra a palabra, cuando se dice.** Cada palabra sube desde abajo (+54 px → 0 en ~1 s, curva rápida-lenta) y aparece en 1 fotograma, o con un fundido gris → blanco en el 005.
  - Las hojas lo muestran a mitad de entrada: palabras a distinta altura en `001_b002`, «tú crees»; palabras grises en `005_c001` y `005_c050`.
- **La línea de arriba se queda y la de abajo se construye** palabra a palabra: «el día entero / me / me lo pasé / me lo pasé hidratado» (`059_c116`–`c119`), «sin» → «sin culpa» (`059_c110`–`c111`).
- **Cifras con contador** al entrar: `005_c001`–`c004`.
- **Salida:** en los editables antiguos se pasaba con corte seco al bloque siguiente. **Ya no vale:** el editor pidió que todo lleve una animación de salida suave (fundido con desplazamiento o escala), y que el texto sobre un B-roll acabe su salida dentro del B-roll (CORRECCIONES 2026-12-09). El bloque siguiente entra en el mismo sitio.
- **Transición a B-roll:** «corte en negativo» (imagen invertida / glitch): `005_c055`–`c056`.
- Todo **suave**: easy ease fuerte (influencia ≥ 70 %), sin rebotes ni saltos (CORRECCIONES 2026-12-07).

## 7. Gráficos junto al texto (contraejemplos del 056 v2)
- **Los gráficos juegan con el texto** (corrección del editor, 056 «6 horas», 2026-12-07): un icono o una tarjeta no van siempre aparte. Se buscan los huecos del bloque y el gráfico los rellena hasta cerrar el rectángulo:
  - la cifra gigante ocupa todo el alto, del texto de arriba al final del gráfico;
  - a su lado va el texto pegado (pequeño a la derecha, grande, medio a la izquierda);
  - la baldosa glass del icono llena el hueco que deja la línea corta;
  - la tarjeta glass entra debajo, se mete en la curva de la cifra y llega al mismo borde derecho.
  Ref. `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/BIEN_056_6horas_editor_grafico_integrado.png`.
  **Otros ejemplos en las referencias** (estudio del Revisor):
  - **La pastilla y la línea salen de la palabra** `005_c004`. «años» va dentro de una pastilla blanca que se mete en la curva del «2» de **32**. De la pastilla baja una línea fina vertical que prolonga el bloque. Ese es el mismo gesto del 6 con la batería. Antes, el contador fantasma 14 → 28 → 32 (`005_c001`–`c003`).
  - **La palabra enmarcada como parte del esquema** `005_c010`–`c013`.
    - «hipogonadismo / **funcional**»: «funcional» va dentro de una pastilla de contorno.
    - Dos líneas horizontales salen de la pastilla hasta los bordes.
    - El esquema cerebro → ✕ → T cuelga debajo, centrado con el texto.
  - **El icono sobre una letra** `005_c024`–`c025`: «de mucho / **ESTRÉS**» con la baldosa glass posada sobre la tilde (ver el modelo bueno, abajo).
  - **Los iconos cuentan lo que dice el texto** `001_b002`–`b004`.
    - «tres cafés para poder»: tres baldosas con taza en fila, justo debajo y al ancho del texto (texto x 189–891, fila ≈ x 130–950).
    - En «tú crees» `001_b004` las mismas tazas se tachan con una ✕ roja: el gráfico cambia con la frase, no se cambia de gráfico.
  - **Una baldosa por palabra que se va sumando** `002_b014`–`b016`. Salen debajo del texto, empezando por la izquierda, cada una al decir su palabra:
    - «Otro entrenador» → retrato 1;
    - «otro nutricionista» → retrato 2;
    - «otro doctor» → retrato 3.
  - **El texto enmarca la foto** (V13) `001_b052`, `001_b053`, `001_b060`: título arriba y remate abajo al ancho de la foto («mira mi cliente David / [foto] / empresario»). La foto es el centro del bloque.
  - **Línea con punto que une texto e imagen** `005_c072`: «un poco bajo / [foto] / el lado hormonal», con una línea que entra desde la esquina hasta un punto bajo el texto.
  - ⚠️ **Versión antigua, no copiar la posición** `004_b027`. La luna y la batería glass van sueltas arriba a la izquierda, lejos de la lista «¿Duermes bien? / ¿Amaneces…». Son los mismos iconos del 056, pero con la regla nueva irían metidos en los huecos del bloque, como en `BIEN_056_6horas…`.
- Objeto o foto: **siempre en baldosa o icono glass, nunca suelto.** Si el subtítulo ya da la cifra, no se repite en una tarjeta. Contraejemplo: `FORMATO_EJEMPLOS/MAL_056_taza_suelta_y_cifra_repetida.png`.
- Gráfico de medio cuadro: **nunca un velo que oscurezca la pantalla.** Va en una ventana glass v2 con Gabriel recortado delante. Contraejemplo: `FORMATO_EJEMPLOS/MAL_056_cortisol_oscurece_pantalla.png`.
- Icono en horizonte o arco: **siempre dentro de un círculo**, centrado sobre la línea del arco, con TODO el texto debajo, sin oscurecer por encima del arco y con un degradado claro que se desvanece por debajo, halo discreto que sigue al círculo (`FORMATO_EJEMPLOS/ref_005_horizonte_oscuro_arriba_claro_abajo.png`). Contraejemplo con texto arriba y abajo: `FORMATO_EJEMPLOS/MAL_056_horizonte_texto_arriba_y_abajo.png`. Contraejemplo: `FORMATO_EJEMPLOS/MAL_056_horizonte_icono_sin_circulo.png`.
- Tarjeta que acompaña a un bloque: **en caja con él** (mismo ancho, bordes alineados, ≈25–30 px debajo).
- Modelo bueno: «de mucho / **ESTRÉS** / prolongado» del 005 `005/_HOJA_005_01` (n.º 024, entrando). Lleva el icono en baldosa sobre la tilde y una línea con punto. Ver `REF_005_ESTRES_ICONO_PUNTO.md`.

---

## 8. Lista de comprobación «antes de entregar» (las que más se rompen)
Revisar con `ae_render_frame` + `contactSheet` en cada bloque compuesto y en 1 de cada 5 simples.

1. ☐ **Ningún texto en la cara.** Borde de arriba ≈ una cabeza bajo la barbilla. Los bloques del mismo plano van a la misma altura.
2. ☐ **Nada por debajo de y = 1700** y nada a menos de ~60 px de los bordes laterales (salvo el roto).
3. ☐ **Ningún texto termina en coma.** Punto final solo si cierra la idea. Preguntas con ¿ ?.
4. ☐ **Signos colgando:** la letra, no el «¿», «?» o «.», toca el borde de la caja.
5. ☐ **Interlineado pegado:** entre líneas de un bloque, 0 a −20 px. No se ve fondo entre líneas.
6. ☐ **Compuestos en caja:** las líneas comparten un borde (izquierdo, derecho o ambos). Nada «suelto» a la deriva (`MAL_056_6horas…`).
7. ☐ **V5 en diagonal**, contra bordes opuestos de la grande. Nunca las tres centradas.
8. ☐ **Remate apilado:** frase partida → la de arriba se alarga y el remate va debajo, más grande, al mismo ancho.
9. ☐ **Cifra = bloque propio a ×4,5–5,5.** Unidad dentro o pegada; texto a 90 px alineado contra la cifra, con base común.
10. ☐ **Jerarquía clara:** pequeña ≈ 80–90 px, grande ×1,7–2,9. No hay dos tamaños «casi iguales» en el mismo bloque.
11. ☐ **Un solo peso en todo el reel.** El énfasis por tamaño. Ámbar solo en una palabra y en un momento clave.
12. ☐ **Proporción:** ~70 % línea simple. Compuestos solo en palabras clave. Roto 1–4 por reel.
13. ☐ **Animación suave**, palabra a palabra con lo que se dice, sin rebotes ni saltos. Contador en las cifras.
14. ☐ **Gráficos:** nada suelto (todo en glass); sin velos que oscurezcan; iconos en círculo; ningún dato repetido entre tarjeta y subtítulo; tarjeta en caja con su bloque.
15. ☐ **POV:** sin plenos ni sólidos. B-roll de películas con transición «corte en negativo». El texto sigue el pecho de Gabriel.
- **Frase larga + cifra:** partir la frase en 2 líneas medianas apiladas, con la cifra AL LADO y la altura de las dos juntas, puntuación pequeña. Bloque rectangular cerrado; no una línea arriba y la cifra gigante sola debajo (056: «¿después / de las 2?»).
