# Estilo de edición · Gabriel Fernández (Impact Protocol)

Fuente: análisis de los 4 editables de la semana 01 (`05_REFERENCIAS/EDITABLES_SEMANA-01`), sus exports, sus .aep
(leídos por dentro: fuentes, efectos, expresiones) y las instrucciones del editor (2026-12-07).
Todo lo que el editor corrija se apunta en `00_SISTEMA/CORRECCIONES.md` y luego se sube aquí.

## 1. Formato de entrega
- **Resolución de trabajo:** secuencias de Premiere y comps de After SIEMPRE a 1080×1920, aunque la toma sea 4K (se escala dentro). Nunca comps 4K.
- 1080×1920, 30 fps, H.264 .mp4.
- Nombre del export: `NNN_GABRIEL-FERNANDEZ_REEL_SEMANA-XX_SLUG_vN.mp4` (ej. `001_GABRIEL-FERNANDEZ_REEL_SEMANA-01_TRES-CAFES-EDAD_v1.mp4`).
- Duración típica: 60–105 s.
- Flujo: el motion de After entra en Premiere por **Dynamic Link** (comp `NNN_SLUG_FINAL` en la secuencia `NNN_SLUG_v1`); se revisa y exporta desde Premiere.

- **Material HDR del iPhone (HLG/Dolby Vision):** normalizarlo a SDR Rec.709 en la ingesta con `06_HERRAMIENTAS/scripts/normalizar_hdr.ps1`. Si no, en After se ve sobreexpuesto.

## 2. Tono visual
- Masculino, de valor, testosterona, disciplina, éxito. Nada infantil, nada de colores chillones ni emojis de dibujos.
- Paleta: texto blanco puro; negro; grises oscuros glass. Acentos solo en datos/gráficos: azul (#3B82F6 aprox.),
  morado (#8B5CF6), rosa (#EC4899), cian (#22D3EE), amarillo de marca de laboratorio. Ámbar/dorado en iconos 3D (grasa).
- Iconos 3D tipo "glossy" (gota de grasa ámbar, molécula de testosterona azul, estrógeno rosa) sobre tarjeta glass.

## 3. Tipografía (lo más importante)
- **Helvetica Neue** (instalada en este PC). Un solo peso en todo el reel (Medium); el énfasis se hace con **tamaño**, no con Bold.
- Ajuste base (panel Carácter del editor): **Medium · 90 px · interlineado Auto · tracking −55 · kerning Medidas · relleno blanco · sin trazo**.
- **Medido en los .aep reales:** base 80 px en 001/003, 88 px Bold en 002 y **90 px Medium en 004** (el más reciente = panel del editor); tracking −55, centradas,
  y el tamaño final se da con la **escala de la capa**, no cambiando el cuerpo de letra:
  línea normal 100–126 %, enlace pequeño 69–100 %, palabra clave 160–260 %, cifra gigante 377–680 % ("1,300", "40").
  Regla de trabajo: tipografía base según el panel del editor (90 px), jerarquía por escala de capa como en los editables.
- Texto negro (0,0,0) sobre plenos blancos o fondos claros (collage, "Porque no hay"); blanco en todo lo demás.
- Inter 18pt solo dentro de motions/plantillas del plugin (tarjetas, etiquetas pequeñas). SF Pro Text en la caja de comentario de IG.
- Sombra muy sutil para legibilidad sobre fondos claros (preset "Sombra paralela para textos blancos sutil").

## 4. Diagramación de subtítulos
**Catálogo completo de variantes medidas (V1–V15), proporciones y reglas: `DIAGRAMACION_SUBTITULOS.md`.** Manda sobre lo de abajo.
Los subtítulos NO son una línea plana: cada bloque es una pequeña composición tipográfica.
- **Jerarquía de tamaños** en el mismo bloque: palabras de enlace pequeñas (≈45–60 px), palabra clave grande
  (≈110–180 px, Bold), cifras/horas gigantes (≈250–400 px: "40", "6PM", "200", "11", "1,300").
- **Escalonado**: las palabras pequeñas se apoyan arriba-izquierda o abajo-derecha de la grande
  ("si a los / **40 años** / tú necesitas", "de lo que / **tú crees**", "pero tu metabolismo / **dicta** / cómo tú envejeces").
- 1 a 4 palabras por bloque (el plugin corta inteligente: no termina en "de/que/en", no separa número+palabra).
- **Posición**: centrado horizontal, a la altura del pecho de Gabriel (≈55–62 % de la altura cuando está de pie,
  ≈75 % cuando está sentado). **Nunca tapa la cara.**
- **Texto detrás de Gabriel**: las palabras grandes se ponen detrás del cuerpo con rotoscopia
  (módulo Rotoscopia del plugin → capas "ROTO · persona" + "ROTO · mate"; los mates quedan en `PROJECTS/AE/ROTO`).
  Usarlo en momentos clave, no en todos los bloques.
- **V5 en diagonal, en caja** (corrección del editor, 056 «¿cuántas / **HORAS** / duermes al día?», regla para todos): en un sándwich las líneas pequeñas NO van centradas: van contra **bordes opuestos** de la palabra grande: arriba a la **izquierda** y abajo a la **derecha** («¿cuántas / HORAS / duermes al día?»), **o** arriba a la **derecha** y abajo a la **izquierda** («y tener / MÁS ENERGÍA / y motivación»): valen las dos diagonales (la puntuación «¿ ?» cuelga fuera de la caja: la letra, no el signo, toca el borde). Interlineado pegado: base de la de arriba a 3–6 px del tope de las mayúsculas de la grande, casi tocando (052, caso 3.16); tope de las ascendentes de la de abajo ≈8 px bajo la base de la grande. Tamaños del 056: enlaces 85 % (≈76 px), clave 240 % (≈216 px). Capas centradas movidas a mano (x 293 / 540 / 663).
- **Juntar frases que van juntas y sacar la cifra gigante a un lado** (corrección del editor, 056 «entre las **8** de la mañana»): si dos bloques seguidos son una sola idea con un número (hora, cantidad: «entre las 8 / de la mañana», «y las 2 / de la tarde»), se unen en un solo bloque: el número va en **capa propia, gigante (≈330 px ≈ 3,7× la base)**, a la **derecha**; las dos partes del texto se apilan a su izquierda a 90 px, **alineadas a la derecha contra el número** (borde derecho común), interlineado apretado (líneas base a ≈66 px = 0,73× el tamaño); la **línea base del número ≈ la de la línea de abajo** (el número sobresale por arriba). La línea de arriba entra con su palabra y se alarga hasta el final del bloque; el número entra cuando se dice.
- **Degradado en la línea de arriba** (recurso del editor, se usa a veces; 056 «¿Cuántos cafés tomas / **al día?**»): a la línea pequeña de arriba se le pone una máscara rectangular en modo Sumar que la cubre entera por arriba y termina **≈7 px por encima de su línea base**, con **calado (mask feather) 18 px**. La parte baja de las letras se desvanece justo donde entra el remate grande, que sube hasta tocar esa línea base; da profundidad. Sin animar la máscara.
- **Remates cortos que llegan al tope de 200 px**: se alinean a la **derecha** con el borde derecho de la línea de arriba (la interrogación o el punto pueden sobresalir ~15 px), no centrados (056 «al día?»).
- **Alargar la frase de arriba y apilar** (corrección del editor, 056 «mantener tu cortisol / **bajo control.**»): cuando una frase se parte en dos bloques seguidos y el segundo remata la idea, NO van por separado: se alarga la capa del primero hasta el final del segundo (mismo out) y el segundo se diagrama **debajo, más grande**. Medidas del editor: arriba se queda a 90 px (escala ~96 %), abajo sube a **148 px (≈1,6×)** hasta ocupar **el mismo ancho** que la línea de arriba (bloque en caja, bordes izquierdo y derecho alineados; la puntuación puede sobresalir); **interlineado muy apretado**: línea base de abajo ≈104 px bajo la de arriba, las mayúsculas de abajo casi tocan la línea de arriba.
- **Legibilidad en tomas muy claras**: Tomas muy claras (cielo blanco, suelo claro) → bajar las altas luces de la toma (Sombras/iluminaciones + Niveles, −10–15 %, viñeta sutil, que siga natural) y reforzar la sombra del subtítulo (sombra paralela negra 50–60 %, distancia 0–2, suavizado 25–35; si no basta, resplandor exterior negro muy difuso 25–30 %). **Nunca caja ni sólido, sin trazo.**
- Animación palabra a palabra con el motor del plugin (expresiones "GF · Retraso (s)", "GF · Curva aparición",
  "GF · Curva movimiento"). Entrada suave con un poco de blur/subida; nada de rebotes exagerados.
- **Listas**: viñetas "•" alineadas a la izquierda que se van sumando ("• optimizar su testosterona / • reprogramar tu metabolismo / • maximizarla").
- Palabras con énfasis (cifras, "GRATIS", "normales", "disciplinado") pueden ir en mayúsculas o más grandes.

### 4.1 Cómo están construidos de verdad (medido en los .aep)
- **Una capa por línea** del bloque (`SUB · tengo`, `SUB · 40`, `SUB · años`), cada una con su escala y posición:
  escalonado real = "tengo" x≈302 · "40" centrado al 491 % · "años" x≈815.
- Bloques que van **detrás de Gabriel** (roto) se colocan arriba, y≈288–642.
- **Cifra gigante de fondo** (plenos, solo en "A cámara"): número al 1338 % y **opacidad 40 %** sobre negro, con la frase
  pequeña blanca encima ("2" + "protocolos iguales"). Plantilla `PL_CIFRA_GIGANTE_FONDO`.
- **Listas**: capas `LISTA ·` a 66 px, justificadas a la izquierda, emparentadas a un `Null · control`, entran línea a línea.
- **Motor GF** (efectos en cada capa SUB): marcador por palabra; *Aparición* = opacidad 0→100 en 1 frame;
  *Movimiento* = posición Y +54 px → 0 en 1 s, curva rápida-lenta (influencia salida 15 / entrada 90). Retraso por defecto 0,12 s.
- **Interlineado apretado siempre**: si la línea de abajo es más grande, la de arriba se apoya casi tocándola («puede optimizar su / metabolismo»); así se funde igual que con la máscara de degradado.
- **Escalonado en las dos diagonales** (arriba izquierda y abajo derecha, o arriba derecha y abajo izquierda: «y tener / más energía / y motivación»), nunca centrado.
- **Palabra en el hueco**: una palabra corta se mete en el vacío que deja una palabra o número gigante («50 años»), cuando hace falta.
- **Palabra en color de marca**: una palabra clave en ámbar (≈#F5A800, por confirmar), con comillas “ ” del mismo color si va con ironía («estaba “bien”»). Solo en momentos clave.
- **Transición entre planos**: `Transición · flash` = sólido blanco, opacidad 0→100→0 en 2+2 frames en el corte.
- **Pantalla dividida**: gráfico arriba (1080×960) + A-roll abajo, con barra de progreso; plantilla `PL_PANTALLA_DIVIDIDA_ANALISIS`.

## 5. Gráficos y plantillas recurrentes (reutilizables)
- **Lo que coloca el editor se respeta:** si pide arreglar la animación de algo que él colocó o escaló a mano, solo se tocan las keys. Su posición y su tamaño finales quedan idénticos (056, taza).
- **Horizonte de pasos sobre la toma:**
  - círculo centrado sobre la línea del arco y TODO el texto debajo, en 2 líneas;
  - por encima del arco, la toma sin oscurecer;
  - por debajo, un degradado claro que se desvanece;
  - halo discreto, hijo del círculo, que lo sigue cuando rueda;
  - icono a ≈60 % del círculo;
  - mientras está el horizonte, su texto hace de subtítulo (se apagan los subtítulos normales).
  Librería `gf_horizonte_lib.jsx`.
- **Los gráficos juegan con el texto** (corrección del editor, 056 «6 horas», 2026-12-07): un icono o una tarjeta no van siempre aparte. Se buscan los huecos del bloque y el gráfico los rellena hasta cerrar el rectángulo:
  - la cifra gigante ocupa todo el alto, del texto de arriba al final del gráfico;
  - a su lado va el texto pegado (pequeño a la derecha, grande, medio a la izquierda);
  - la baldosa glass del icono llena el hueco que deja la línea corta;
  - la tarjeta glass entra debajo, se mete en la curva de la cifra y llega al mismo borde derecho.
  Ref. `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/BIEN_056_6horas_editor_grafico_integrado.png`.
- Palabra-concepto con icono: baldosa glass sobre la tilde o esquina de la palabra gigante, más una línea desde el borde que acaba en un punto: `00_SISTEMA/CONOCIMIENTO/REF_005_ESTRES_ICONO_PUNTO.md` (plantilla `PL_PALABRA_ICONO_PUNTO`).
- Metas, pasos o beneficios en secuencia: «horizonte de pasos». Arco con resplandor, icono en círculo sobre la cresta y frase debajo, un paso cada ≈2 s, sin fondo negro y con Gabriel recortado delante: `00_SISTEMA/CONOCIMIENTO/REF_005_HORIZONTE_PASOS.md` (plantilla `PL_HORIZONTE_PASOS`).
- Preguntas/enumeraciones: lista con timeline de puntos + iconos 3D en baldosas glass detrás de Gabriel (roto), uno a uno: `00_SISTEMA/CONOCIMIENTO/REF_LISTA_PREGUNTAS_ICONOS.md`.
- **Gráfico en caja con el bloque de texto (editorial)** (corrección del editor, 056 «yo evito / la cafeína a toda costa» + tarjeta «Mi ventana de café»): cuando un gráfico acompaña a un bloque, se ensancha hasta **el mismo ancho que el bloque** (bordes izquierdo y derecho alineados con el texto, sin contar la puntuación) y va **debajo, a ≈25–30 px**. Se ensancha la tarjeta y la pista, nunca se escala el texto ni los iconos del gráfico. Y frases que son una sola idea («yo evito» + «la cafeína a toda costa») van en un solo bloque.
- **Glass nuevo (referencia del editor 2026-12-07, `00_SISTEMA/CONOCIMIENTO/FORMATO_EJEMPLOS/ref_glass_editor.png`)**: tarjeta oscura casi negra translúcida, esquinas muy redondeadas, **borde fino de luz** (más brillante en las esquinas arriba-izq y abajo-der, casi invisible en el resto), **mancha de color difusa** (naranja/rojo de la paleta o el acento del dato) detrás o asomando por una esquina y vista a través del desenfoque, **reflejo brillante** en una esquina y un **barrido de luz** (CC Light Sweep) que cruza la tarjeta al entrar. Manda sobre el glass anterior.
- **Imágenes dentro de gráficos: nunca con fondo negro ni de color.** Recortadas (PNG con alfa) o regeneradas sin fondo (056 «cafe_pocillo.png» con fondo negro no sirve).
- **Tarjeta glass oscura** (script `glass_cards.py`): cuadrado 300 px, radio exterior 40 / interior 28, relleno
  (20,20,24) al 27 %, brillo degradado arriba, borde 1.5 px blanco translúcido más fuerte arriba-izquierda, sombra
  blur 26 al 55 %, foto o icono dentro. Entrada: ease-out cúbico 14 fr con escala 0.9→1, sube 46 px, blur 10→0.
  Salida: ease-in 10 fr. Centro vertical y≈1440 (debajo del subtítulo).
- **Esquema de ciclo** con tarjetas glass + flechas finas (Testosterona → Grasa → Estrógeno, Cortisol).
- **Burbujas de chat** estilo iMessage (degradado morado→azul) para preguntas del público ("Gabriel, ¿qué hago?").
- **Gráfico de líneas** en tarjeta blanca (Estrés alto: Cortisol rojo / Testosterona azul / Músculo gris).
- **Tarjeta de resultado** glass oscura: "−18 lb de grasa / en menos de 4 meses" + tarjeta del cliente (foto, nombre, profesión).
- **Análisis de sangre**: documento en 3D con cámara, filas resaltadas en colores (azul, morado, rosa, cian).
- **Testimonio**: foto del cliente en tarjeta redondeada + nombre + edad; antes/después; collage "1,300 hombres".
- **CTA final**: caja de comentario de Instagram escribiendo "TESTO" (comenta la palabra).
- Glassmorfismo es el lenguaje preferido de Gabriel para iconos e imágenes.
- **Tarjeta glass medida (001):** rectángulo redondeado, relleno blanco 10 %, trazo blanco 45 %, sombra paralela
  (opacidad 90, distancia 4, suavizado 14). Tachado: "X" roja (1, 0.23, 0.19) trazo 16 con Trim Paths en 5 frames.
- **Iconos 3D "jelly"** (Higgsfield) dentro de baldosa glass con borde blanco y **resplandor del color del tema**
  (ámbar grasa, rojo cortisol, rosa estrógeno, azul testosterona).
- **Análisis de sangre (003):** hoja 5100×6600 en 3D emparentada a `PAPEL · control`, cámara que recorre filas (21 claves),
  filas resaltadas con "rotuladores" de color, grano + viñeta 22 %, fondo blanco.
- **Collage de resultados (003):** fondo gris claro degradado, foto protagonista grande y luego tarjetas en rejilla 3×3
  (paso 316 px) que entran cada ~0,3 s, todo en un null `GF · acercamiento` que escala 100→106 %; texto negro arriba y cifra gigante abajo.
- Todas las plantillas están en `04_PLANTILLAS/AE/GF_PLANTILLAS.aep` (lista en `04_PLANTILLAS/INDICE.md`).

## 6. B-roll
- Cómo entra el B-roll de películas en POV (duración, transiciones, frecuencia) y la franja de color: `00_SISTEMA/CONOCIMIENTO/REF_059_FRANJA_Y_BROLL.md`.
- **Los POV sí llevan B-roll** (dato del cliente, 2026-12-07): inserciones de escenas de películas o planos que ilustran lo que dice. Fuentes: Yarn (getyarn.io, clips de películas de mejor calidad; valen en horizontal), Pinterest (frames), buscadores de escenas de cine por tema, y ClipCafe para frases o momentos concretos. Siguen prohibidos los sólidos y las animaciones a pantalla completa.
- Propio de Gabriel: `03_RECURSOS_GABRIEL/03_BROLLS` (autos, entrenamiento, familia, lifestyle, viajes, resultados, IA…),
  fotos en `02_FOTOS`, testimonios en `06_TESTIMONIOS`.
- **Motivacionales**: frames/escenas de películas (blanco y negro, cinematográfico, hombres de traje, multitudes, ciencia
  ficción "PROTOCOL") para el tono de valor/testosterona.
- Stock vertical (Envato/Artgrid 2160×3840) para situaciones: hombre cansado en la cama, empresario estresado, barriga.
- **Reels POV: NO se meten pantallas de fondo plano (= sólidos) ni animaciones que corten el B-roll.** Formato de edición de referencia: `FORMATO_POV_GRAFICOS_ENCIMA.md`. El B-roll manda; los gráficos
  van encima del B-roll, nunca reemplazándolo con un fondo liso.

## 7. Cámara y movimiento (After Effects)
- **Formato webinar:** acercamientos a Gabriel en las frases clave y empuje lento del texto en los sólidos, con curva de arranque rápido y cola larga (pico al 15–20 %, influencias ≈10–15 % / ≈85–95 %). Modelo: `04_PLANTILLAS/AE/CURVA_VELOCIDAD_CAMARA_WEBINAR.png`.
- Toda cámara animada va **emparentada a un Null** ("CAM · control"). Se anima el null, no la cámara.
- Los zooms se hacen en el **eje Z** (posición Z del null), no con escala.
- Velocidad suavizada (curvas tipo Flow del plugin, por defecto "Fast - Slow").
- **Motion blur al final**: se activa (capas + interruptor de comp) solo en el último paso antes de renderizar,
  para que el proyecto no vaya lento mientras se trabaja.
- **Todas las capas visibles en 3D** (textos, gráficos, roto, ajustes): así se mueven con la cámara y nada «flota» aparte (2026-12-07).
- Zooms **al rostro** en frases importantes: el null se desplaza en X/Y además de Z para que la cara quede fija mientras se acerca.
- Profundidad de campo de cámara permitida en gráficos 3D.
- Medido en los editables: `Cámara N` emparentada a `Null · Cámara N`, zoom 1600, sin DOF; en el análisis la cámara
  arranca en Z≈−1883 y recorre la hoja con 21 claves.

## 8. Sonido
- **Voz: picos entre −6 y −3 dB, las dos voces igualadas** (regla del editor; medir con `volumen_frases.py`).
- SFX solo en **momentos clave** (aparición de una cifra, gráfico, CTA, transición importante). No uno por palabra.
- Nivel por defecto de SFX: **−15 dB** (ajuste del plugin); en los editables −15 a −17 dB.
- Ojo: el plugin en automático mete un `SFX · subida` por palabra (el 003 tiene 50 capas SFX). Por regla del editor,
  **apagar el SFX automático** y dejar solo los de momentos clave.
- Voz mejorada con Adobe Podcast (Enhance Speech / Sound Lift) antes de montar.
- Música de fondo puesta en Premiere ("BASE+MUSICA") y audio de voz mejorado ("AUDIO_MEJORADO").
- **Música de fondo (2026-12-10):** biblioteca propia en `03_RECURSOS_GABRIEL/05_AUDIO/MUSICA/`, que se va intercalando reel a reel (`MUSICA_BIBLIOTECA.md`).

## 9. Tipos de video
| Tipo | Qué es | Claves |
|---|---|---|
| **A cámara** | Gabriel habla mirando a cámara (cocina, patio, sala) | Subtítulos diagramados, texto detrás de él, gráficos glass, algunos plenos negros/blancos con texto, CTA "TESTO" |
| **POV** | Situación/pregunta de alguien ("Oye Gabriel, mi pareja…") y Gabriel responde | Mucho B-roll; **sin fondos planos ni animaciones que corten el B-roll**; texto y gráficos encima |
| **Motivacional** | Discurso de valor/disciplina | B-roll de Gabriel + **frames de películas**, tono cinematográfico, masculino; subtítulos más grandes/dramáticos |

Comparten recursos: tipografía, glass, plugin, SFX, plantillas.

### Correcciones del formato webinar (2026-12-11)
Sólidos con zoom visible del texto (100→108 %). Gabriel siempre centrado. Descartes con iconos y cifras que se tachan, no cuadros de texto. CTA de anuncio con cursor que hace clic, sin flechas. Sin frames sueltos entre cortes y B-roll. Siempre música de cama.
