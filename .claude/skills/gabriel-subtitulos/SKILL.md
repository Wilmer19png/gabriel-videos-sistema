---
name: gabriel-subtitulos
description: Diagramación de subtítulos de los reels de Gabriel en After Effects (Helvetica Neue, jerarquía de tamaños, escalonado, texto detrás con roto, animación GF). Usar al crear o corregir subtítulos de cualquier reel de Gabriel.
---
# Subtítulos de Gabriel

Lee primero `00_SISTEMA/CORRECCIONES.md` (reglas de subtítulos) y `00_SISTEMA/CONOCIMIENTO/ESTILO_GABRIEL.md` §3–4.

## LO PRIMERO
Lee `00_SISTEMA/CONOCIMIENTO/DIAGRAMACION_SUBTITULOS.md` (catálogo de las 15 variantes medidas en los editables, con
imágenes en `DIAGRAMACION_EJEMPLOS/`). Cada bloque se diagrama con una variante de ese catálogo.

## Base
- Helvetica Neue **Medium 90 px**, interlineado Auto, tracking −55, kerning Medidas, blanco, sin trazo.
- Un mismo peso en todo el reel (Medium; Bold solo si el reel entero va en Bold, como el 002). **El énfasis es tamaño, no peso.**
- Comp 1080×1920, centrado. Línea base a la altura del pecho (y≈1010–1170). Nunca sobre la cara.
- Nada por debajo de y≈1700 (interfaz de Instagram). Ancho máx. ≈980 px.

## Construcción (como los editables)
- Una capa de texto por línea, nombre `SUB · <texto>`; el tamaño final se da con la **escala de la capa**.
- Palabra clave = 2–2,5× base (≈180–220 px); cifras 4–8× (≈350–600 px); enlaces 0,6–1× base.
- Las líneas de un bloque **se tocan o se pisan** (hueco 0 a −15 px). Nada de aire entre líneas.
- Listas: capas `LISTA ·` 54–72 px, a la izquierda, emparentadas a `Null · control`.
- Texto negro solo sobre fondos claros.
- **Tomas muy claras** (CORRECCIONES 2026-12-07, 056): el subtítulo sigue blanco. Se bajan las altas luces de la toma (Sombras/iluminaciones + Niveles −10–15 %, viñeta sutil, natural) y se refuerza la sombra del subtítulo solo en ese reel: sombra paralela negra 50–60 %, distancia 0–2, suavizado 25–35; si no basta, resplandor exterior negro muy difuso 25–30 % (una 2.ª sombra a distancia 0). **Nunca caja ni sólido, sin trazo.** Ejemplo: `02_PRODUCCION/056_POV_SUENO-Y-CAFEINA/04_PROYECTOS/AE/scripts/legibilidad_056.jsx`.

## Diagramar cada bloque
- **Roto que no se usa no se hace:** si hay roto, la palabra va de verdad detrás del sujeto y se sigue leyendo (056: DURMIENDO, CAFÉS).
- **Toda pieza tiene animación de salida:** nada desaparece de golpe.
- **La franja se dibuja de izquierda a derecha** al entrar y sale con animación.
- **B-roll propio diagramado:** sobre los clips propios de Gabriel, el texto se compone con el plano y lleva roto (la palabra clave detrás de él o del objeto), con todas las reglas de diagramación. No va en la posición fija del A-roll.
- **Los gráficos juegan con el texto** (corrección del editor, 056 «6 horas», 2026-12-07): un icono o una tarjeta no van siempre aparte. Se buscan los huecos del bloque y el gráfico los rellena hasta cerrar el rectángulo:
  - la cifra gigante ocupa todo el alto, del texto de arriba al final del gráfico;
  - a su lado va el texto pegado (pequeño a la derecha, grande, medio a la izquierda);
  - la baldosa glass del icono llena el hueco que deja la línea corta;
  - la tarjeta glass entra debajo, se mete en la curva de la cifra y llega al mismo borde derecho.
  Ref. `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/BIEN_056_6horas_editor_grafico_integrado.png`.
- Preguntas/enumeraciones: lista con timeline de puntos + iconos 3D en baldosas glass detrás de Gabriel (roto), uno a uno: `00_SISTEMA/CONOCIMIENTO/REF_LISTA_PREGUNTAS_ICONOS.md`.
- **Gráfico en caja con el bloque de texto (editorial)** (corrección del editor, 056 «yo evito / la cafeína a toda costa» + tarjeta «Mi ventana de café»): cuando un gráfico acompaña a un bloque, se ensancha hasta **el mismo ancho que el bloque** (bordes izquierdo y derecho alineados con el texto, sin contar la puntuación) y va **debajo, a ≈25–30 px**. Se ensancha la tarjeta y la pista, nunca se escala el texto ni los iconos del gráfico. Y frases que son una sola idea («yo evito» + «la cafeína a toda costa») van en un solo bloque.
- **V5 en diagonal, en caja** (corrección del editor, 056 «¿cuántas / **HORAS** / duermes al día?», regla para todos): en un sándwich las líneas pequeñas NO van centradas: van contra **bordes opuestos** de la palabra grande: arriba a la **izquierda** y abajo a la **derecha** («¿cuántas / HORAS / duermes al día?»), **o** arriba a la **derecha** y abajo a la **izquierda** («y tener / MÁS ENERGÍA / y motivación»): valen las dos diagonales (la puntuación «¿ ?» cuelga fuera de la caja: la letra, no el signo, toca el borde). Interlineado pegado: base de la de arriba a 3–6 px del tope de las mayúsculas de la grande, casi tocando (052, caso 3.16); tope de las ascendentes de la de abajo ≈8 px bajo la base de la grande. Tamaños del 056: enlaces 85 % (≈76 px), clave 240 % (≈216 px). Capas centradas movidas a mano (x 293 / 540 / 663).
- **Juntar frases que van juntas y sacar la cifra gigante a un lado** (corrección del editor, 056 «entre las **8** de la mañana»): si dos bloques seguidos son una sola idea con un número (hora, cantidad: «entre las 8 / de la mañana», «y las 2 / de la tarde»), se unen en un solo bloque: el número va en **capa propia, gigante (≈330 px ≈ 3,7× la base)**, a la **derecha**; las dos partes del texto se apilan a su izquierda a 90 px, **alineadas a la derecha contra el número** (borde derecho común), interlineado apretado (líneas base a ≈66 px = 0,73× el tamaño); la **línea base del número ≈ la de la línea de abajo** (el número sobresale por arriba). La línea de arriba entra con su palabra y se alarga hasta el final del bloque; el número entra cuando se dice.
- Franja de color y B-roll de películas en POV: ver `00_SISTEMA/CONOCIMIENTO/REF_059_FRANJA_Y_BROLL.md`.
- **Interlineado siempre apretado:** nunca hay mucho espacio entre líneas. Si la de abajo es más grande, la pequeña de arriba se apoya casi tocando su altura de mayúsculas («puede optimizar su / **metabolismo**»). Así se consigue el mismo fundido que con la máscara, sin la máscara.
- **Escalonado en cualquiera de las dos diagonales:** pequeña arriba a la izquierda y pequeña abajo a la derecha, o al revés: pequeña arriba a la derecha y pequeña abajo a la izquierda («y tener / **más energía** / y motivación»). Siempre contra los bordes opuestos de la grande y casi tocándola, nunca centradas.
- **Palabra en el hueco** (cuando haga falta): si una palabra o número gigante deja un vacío, una palabra corta del bloque se mete dentro de ese vacío, pequeña y pegada («de más de / **50** años», con «años» dentro del 50).
- **Degradado en la línea de arriba** (recurso del editor, se usa a veces; 056 «¿Cuántos cafés tomas / **al día?**»): a la línea pequeña de arriba se le pone una máscara rectangular en modo Sumar que la cubre entera por arriba y termina **≈7 px por encima de su línea base**, con **calado (mask feather) 18 px**. La parte baja de las letras se desvanece justo donde entra el remate grande, que sube hasta tocar esa línea base; da profundidad. Sin animar la máscara.
- **Remates cortos que llegan al tope de 200 px**: se alinean a la **derecha** con el borde derecho de la línea de arriba (la interrogación o el punto pueden sobresalir ~15 px), no centrados (056 «al día?»).
- **Alargar la frase de arriba y apilar** (corrección del editor, 056 «mantener tu cortisol / **bajo control.**»): cuando una frase se parte en dos bloques seguidos y el segundo remata la idea, NO van por separado: se alarga la capa del primero hasta el final del segundo (mismo out) y el segundo se diagrama **debajo, más grande**. Medidas del editor: arriba se queda a 90 px (escala ~96 %), abajo sube a **148 px (≈1,6×)** hasta ocupar **el mismo ancho** que la línea de arriba (bloque en caja, bordes izquierdo y derecho alineados; la puntuación puede sobresalir); **interlineado muy apretado**: línea base de abajo ≈104 px bajo la de arriba, las mayúsculas de abajo casi tocan la línea de arriba.
1. Lee las palabras de énfasis de `notas_transcripcion.md`.
2. Elige variante (orden del catálogo §3): cifra → V7/V5 · clave al final → V3 · clave al principio → V4 ·
   enlace a ambos lados → V5 o V6 (diagonal) · enumeración → V11 · pico emocional con roto/B-roll de Gabriel → V12 · resto → V1.
3. Proporción objetivo: ~70 % línea simple (2 palabras, máx. 4, ~0,5–0,8 s), ~25 % compuestos, ~5 % palabra sola grande / detrás del roto.
4. Texto detrás de Gabriel: 1–4 por reel, solo en los picos, palabra/cifra de 230–600 px en la zona alta (y≈200–700).
5. Cifras con contador (0→N) al entrar.
6. POV: nada de plenos (V10 en pleno, V13 sobre blanco, V14 prohibidos).

## Animación
- Aplicar con el panel GF Animaciones (motor GF: Retraso + Curva aparición). Preferir entradas suaves (subida corta + desenfoque).
- Parámetros del motor GF en los editables: Aparición = opacidad en 1 frame; Movimiento = Y +54 px → 0 en 1 s
  (influencia 15/90); Retraso 0,12 s.
- SFX del preset apagado salvo en el bloque clave del momento (el plugin por defecto mete un "SFX · subida" por palabra: quitarlo).
- Tras diagramar, revisar con `ae_render_frame` (contactSheet) varios bloques.

## Ejemplos reales
Ver el catálogo (V1–V15). Los más típicos: "algo que es / **normal**" (V3) · "si a los / **40 años** / tú necesitas" (V5) ·
"y tener / **más energía** / y motivación" (V6) · "tengo / **45** / años" (V7) · "de lo que / **tú crees**" (V8).

## Comprobación obligatoria antes de entregar (056 v2, 2026-12-07)
- **Coma final:** ningún bloque termina en coma; se quita siempre.
- **Cifra gigante:** va en el bloque con la regla del número (texto a 90 px pegado contra la cifra, base común y caja cerrada), nunca suelta (mal: «que aunque duerma / 6 / horas,»).
- **Cada bloque, contra las reglas:** interlineado pegado, escalonado en diagonal, palabra en el hueco y caja cerrada.
- **Referencias:** repasar los ejemplos de `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/` (los `MAL_*` son los que NO se hacen) y `GUIA_DIAGRAMACION_REFERENCIAS.md`.
- **Preguntas:** van con ¿ ? completos; si la pregunta se parte en dos bloques, cada bloque lleva su par.
- **Puntuación pequeña:** ¿ ? ¡ ! . , nunca al tamaño de la palabra o cifra gigante. Va al tamaño del texto pequeño, pegada a ella (056: «2?»).
- **Pegado y alineado óptico:** la línea pequeña casi toca la grande y su borde se alinea con el asta de la primera letra grande, no con la caja del texto (056: «buena / RECUPERACIÓN?»).
- **Frase larga + cifra:** partir la frase en 2 líneas medianas apiladas, con la cifra AL LADO y la altura de las dos juntas, puntuación pequeña. Bloque rectangular cerrado; no una línea arriba y la cifra gigante sola debajo (056: «¿después / de las 2?»).
- **Puntuación que no aporta, fuera:** en palabras grandes, si el signo no cambia el sentido, no se pone (056: RECUPERACIÓN sin «?»). Si hace falta, va pequeño.
- Una frase no cambia de posición a mitad: si está diagramada como bloque, no se repite después como subtítulo normal en otro sitio (056, Frame.io).

## Antes de diagramar
Leer `00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md` (casos, cómo partir la frase y medidas de espacios). Es la versión en texto de la guía visual `ARTIFACT_DIAGRAMACION/index.html`. Error más común: bloques con aire. Entre líneas, de 0 a −20 px.
Al hacer los subtítulos, decidir el largo de cada frase con el criterio del §2.1 de esa guía (frases cortas o no). Cada corrección del editor sobre un texto que deje un caso nuevo se añade a la guía (ver la skill `registrar-correccion`, paso 6).
