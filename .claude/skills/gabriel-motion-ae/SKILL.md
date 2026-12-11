---
name: gabriel-motion-ae
description: Reglas de motion graphics para los reels de Gabriel en After Effects: cámara con null y zoom en Z, curvas suaves, motion blur al final, glassmorfismo, gráficos y plantillas reutilizables, SFX clave. Usar al animar cámara, crear gráficos, tarjetas glass o plantillas.
---
# Motion de Gabriel (After Effects)

Lee primero `00_SISTEMA/CORRECCIONES.md` y `00_SISTEMA/CONOCIMIENTO/ESTILO_GABRIEL.md` §5, §7, §8.

## Enlace con Premiere (Dynamic Link)
Todo el motion vive en la comp `NNN_SLUG_FINAL`, que se usa en Premiere por **Dynamic Link** (secuencia `NNN_SLUG_v1`: V1 comp de After, A1 audio nivelado de `_CORTES`). Lo que se cambie en After se ve en Premiere; se exporta desde Premiere. Nunca un .aep suelto sin enlace.

## Cámara
1. Crear null `CAM · control` (3D) y cámara `CAM · 35mm`; **emparentar la cámara al null**. Animar SOLO el null.
2. Zoom = **posición Z** del null (acercar = Z positivo hacia la escena). Nunca escala para zoom de cámara.
3. Curvas: ease suave (influencia 70–85 %) o curva "Fast - Slow" del plugin. Nada lineal.
3b. **Formato webinar (2026-12-11): acercamientos de cámara y del texto en los sólidos con curva «arranque rápido y cola larga»**: pico de velocidad al 15–20 % de la duración y caída suave hasta 0 (1.ª clave influencia de salida ≈10–15 %, 2.ª clave influencia de entrada ≈85–95 %). Ver `04_PLANTILLAS/AE/CURVA_VELOCIDAD_CAMARA_WEBINAR.png`.
4. Profundidad de campo opcional en gráficos 3D (análisis, documentos).
5. **Motion blur: desactivado mientras se trabaja.** Se activa en capas y en la comp solo en el paso final, antes del render.

## Glassmorfismo (lenguaje preferido de Gabriel)
- Preguntas/enumeraciones: lista con timeline de puntos + iconos 3D en baldosas glass detrás de Gabriel (roto), uno a uno: `00_SISTEMA/CONOCIMIENTO/REF_LISTA_PREGUNTAS_ICONOS.md`.
- **Gráfico en caja con el bloque de texto (editorial)** (corrección del editor, 056 «yo evito / la cafeína a toda costa» + tarjeta «Mi ventana de café»): cuando un gráfico acompaña a un bloque, se ensancha hasta **el mismo ancho que el bloque** (bordes izquierdo y derecho alineados con el texto, sin contar la puntuación) y va **debajo, a ≈25–30 px**. Se ensancha la tarjeta y la pista, nunca se escala el texto ni los iconos del gráfico. Y frases que son una sola idea («yo evito» + «la cafeína a toda costa») van en un solo bloque.
- Franja de color y B-roll de películas en POV: ver `00_SISTEMA/CONOCIMIENTO/REF_059_FRANJA_Y_BROLL.md`.
- **Glass nuevo (referencia del editor 2026-12-07, `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/ref_glass_editor.png`)**: tarjeta oscura casi negra translúcida, esquinas muy redondeadas, **borde fino de luz** (más brillante en las esquinas arriba-izq y abajo-der, casi invisible en el resto), **mancha de color difusa** (naranja/rojo de la paleta o el acento del dato) detrás o asomando por una esquina y vista a través del desenfoque, **reflejo brillante** en una esquina y un **barrido de luz** (CC Light Sweep) que cruza la tarjeta al entrar. Manda sobre el glass anterior.
  - **Barrido (CC Light Sweep):** Center animado de FUERA a FUERA de la tarjeta, contando el ancho del sweep. Cruce rápido (≈0,4–0,6 s) con curva de velocidad suave-rápido-suave (influencia ≈80 %), una sola pasada al entrar, recortado por la forma de la tarjeta. Nunca debe quedarse a un lado (corrección del editor, 056).
- **Imágenes dentro de gráficos: nunca con fondo negro ni de color.** Recortadas (PNG con alfa) o regeneradas sin fondo (056 «cafe_pocillo.png» con fondo negro no sirve).
- Tarjeta: radio 40 (interior 28), relleno oscuro (20,20,24) ~27 % + desenfoque del fondo detrás (Desenfoque gaussiano en capa de ajuste
  con máscara de la tarjeta, 30–60), brillo degradado arriba, borde 1.5 px blanco translúcido (más fuerte arriba-izq), sombra blur 26 al 55 %.
- Presets disponibles: `GlassEffect.ffx`, `Liquid Glass Preset Pedro.ffx` (User Presets).
- Alternativa por script: `05_REFERENCIAS/EDITABLES_SEMANA-01/002_REEL_DISCIPLINA-ANTONIO/RESOURCES/PROFESIONALES_GLASS/glass_cards.py`
  (genera PNG con alpha; necesita Pillow).
- Iconos: si no existen, generarlos en Higgsfield (navegador, modo unlimited) con **fondo verde croma #00FF00**, quitarlo con Keylight y montarlos dentro de la tarjeta.
  Guardar en `04_PLANTILLAS/ICONOS/<nombre>.png` para reutilizar.
- Entrada de tarjeta: 14 fr ease-out (escala 90→100 %, sube 46 px, blur 10→0); salida 10 fr ease-in.

## Plantillas reutilizables
- **Antes de crear un gráfico, mirar `04_PLANTILLAS/INDICE.md`**: ya hay 16 comps `PL_` en `04_PLANTILLAS/AE/GF_PLANTILLAS.aep`
  (tachar en glass, ciclos hormonales, chat, CTA comentario IG, gráfica de líneas, resultado cliente, fotos glass,
  iconos glass glow, análisis de sangre 3D, pantalla dividida, collage 1,300, cifra gigante).
  Traerlas con `project.merge` y cambiar textos/fotos.
- Todo gráfico nuevo que pueda repetirse se guarda como comp `PL_` en ese proyecto y se ordena con
  `06_HERRAMIENTAS/scripts/ae_ordenar_plantillas.jsx` (copia el footage a `04_PLANTILLAS/AE/(Footage)`).
- Transición entre planos de los editables: `Transición · flash` (sólido blanco 0→100→0 en 2+2 frames).
- Tarjeta glass medida: relleno blanco 10 %, trazo blanco 45 %, sombra (90 / dist 4 / suav 14).
- Textos editables con nombre de capa claro (`TXT · titulo`), colores en un null `CTRL · colores` con controles de color.
- Apuntar cada plantilla nueva en `04_PLANTILLAS/INDICE.md` (nombre, para qué sirve, reel donde nació).

## SFX
Solo en momentos clave (cifra, gráfico que entra, CTA, transición importante). −15 dB. Biblioteca del plugin (`02_SFX/00 FAVORITOS`).

## POV
Nunca fondos planos (= **sólidos**: blanco, negro o color) ni animaciones a pantalla completa que corten el B-roll. Gráficos encima, con el B-roll visible.
**Formato a seguir: `00_SISTEMA/CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md`** — plano continuo; un gráfico pequeño (glass o línea blanca) por cada dato, junto a las manos o sobre el cuerpo, en el tercio central-bajo; cifras con contador; tarjeta de perfil @gabrielfernandezreal / caja de comentario para el CTA, donde y cuando Gabriel señala. Se copia la edición del video de referencia, nunca su estética (serif amarilla): letras y colores de Gabriel.

## Reglas aprendidas (2026-12-07, revisión 056)
- Todas las capas visibles en 3D; zooms de cámara (null, Z, ease suave) hacia el rostro en frases clave (null en X/Y para fijar la cara). Ej. `056/.../scripts/camara_056.jsx`.
- Gráficos no siempre en recuadro: sueltos, más grandes, a la altura del rostro y detrás de Gabriel (roto); nunca una tarjeta que le tape la cara.
- Icono junto a cifra grande: detrás del texto, grande, con máscara de degradado.
- Gráficas: sin rojo chillón; curva suave blanca con brillo, área translúcida, acento ámbar.
- Un gráfico suelto no debe verse solo: acompañarlo con un segundo elemento que cuente algo.
- **Capas movibles a mano:** la animación de entrada va en un null padre o en el efecto Transformar, y la Posición de la capa queda sin keys. Si el editor la arrastra, no se rompe nada (en el 056 la batería quedó haciendo un viaje de arriba abajo).
- **Lo que coloca el editor se respeta:** si pide arreglar la animación de algo que él colocó o escaló a mano, solo se tocan las keys. Su posición y su tamaño finales quedan idénticos (056, taza).
- **Horizonte de pasos sobre la toma:**
  - círculo centrado sobre la línea del arco y TODO el texto debajo, en 2 líneas;
  - por encima del arco, la toma sin oscurecer;
  - por debajo, un degradado claro que se desvanece;
  - halo discreto, hijo del círculo, que lo sigue cuando rueda;
  - icono a ≈60 % del círculo;
  - mientras está el horizonte, su texto hace de subtítulo (se apagan los subtítulos normales).
  Librería `gf_horizonte_lib.jsx`.
- **Iconos de gráfico:**
  - ≥120 px, junto al bloque de texto y en caja con su ancho (como el «6 horas»); nunca pequeños en una esquina.
  - Si encima del texto caen sobre la cara, van debajo, sobre el pecho.
  - Sin etiquetas que repitan la palabra del subtítulo.
- **Márgenes y tamaños:**
  - Margen de 60 px medido EN PANTALLA, con la cámara incluida, en todo el recorrido (toComp de las esquinas, cada fotograma).
  - Etiquetas de datos dentro de tarjetas ≥40 px.
- **Gráfico y subtítulo:** un gráfico que entra no corta un bloque a medias. Si hace falta, el gráfico empieza donde empezaba el bloque y lleva su texto completo.
- **Roto que no se usa no se hace:** si hay roto, la palabra va de verdad detrás del sujeto y se sigue leyendo (056: DURMIENDO, CAFÉS).
- **Toda pieza tiene animación de salida:** nada desaparece de golpe.
- **La franja se dibuja de izquierda a derecha** al entrar y sale con animación.
- **SFX en frases clave:** activar el interruptor SFX del preset GF en esa capa, a −15 dB, con un sonido de la casa. En las demás capas va apagado.
- **Música de cama:** nunca compite con la voz. Unos 18–20 dB por debajo (≈ −30 LUFS), con fades; sube un poco solo en los silencios.
- **Voces igualadas (POV):** el entrevistador al mismo volumen que Gabriel (±1 LU), tramo por tramo.
