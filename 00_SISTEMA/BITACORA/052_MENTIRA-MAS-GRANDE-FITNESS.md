# 052 · MENTIRA-MAS-GRANDE-FITNESS

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana: 03 (export v1, como el 056 · PENDIENTE de que la confirme el editor)
- Material: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/01_BRUTOS/`
  - 052_REEL_MENTIRA-MAS-GRANDE-FITNESS_TOMA-1.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ (voz limpia + B-roll v2 en Premiere) · b-roll ☑ (v2) · montaje ☑ (v2 en After, sin exportar) · revisión ☑ · export ☑ (v1)

## Transcripción
- Archivos: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/02_TRANSCRIPCION/TOMA-1/` (transcripcion.txt/.json, SUBTITULOS_PALABRA.srt, SUBTITULOS_BLOQUES.srt, texto_subtitulos.txt) · notas: `02_TRANSCRIPCION/notas_transcripcion.md`.
- Contenido: POV pregunta/respuesta. Gancho "¿cuál es la mentira más grande del fitness?" → comer cada 3 h y cardio diario; alternativa: 2–3 comidas y cardio largo 1 vez/semana (insulina, cortisol); prueba social con clientes ejecutivos; CTA "sigue mi página, brother".
- Duración: voz 0:01,1–0:42,9 (≈43 s; ≈39 s tras cortar). Whisper limpio, sin correcciones necesarias; tiempos intactos.
- Cortar: silencios de 1,66 s (0:20,3) y 1,58 s (0:39,5), 1,1 s inicial. Sin tomas repetidas; "Gabriel, Gabriel" y CTA doble son opcionales de recortar.
- Pendiente de confirmar: handle exacto de "Gabriel Fernández Real" para texto en pantalla (no está en el ADN).
## Corte
_Agente cortador · 2026-12-07 · TOMA-1 (única) · POV = corte mínimo._
- Premiere: bin `01_REELS/052_MENTIRA-MAS-GRANDE-FITNESS/{01_BRUTOS,02_SECUENCIAS,03_AUDIO,04_BROLL}`. Secuencia `052_MENTIRA-MAS-GRANDE-FITNESS_CORTES` (id 5c432df2-1214-45a9-9e47-004a3e027eca): 1080×1920, **30 fps exactos**, V1/A1, escala 100 (la toma vertical llena el cuadro).
- **Un solo tramo, sin cortes intermedios:** origen 1,000 s (0:01:00) → 43,000 s (0:43:00, exclusivo). **Duración final 1260 f = 42,0 s (0:42:00).** Secuencia = origen − 1,000 s.
  - Inicio: 3 fotogramas antes de «Oye» (voz desde 0:01:03; valle −51 dB).
  - Final: 4 fotogramas tras «listo.» (voz hasta 0:42:25).
- **Equivocaciones revisadas (ninguna cortada):**
  - «Gabriel, Gabriel»: llamada natural del interlocutor, entonación continua; no es arranque en falso.
  - CTA doble («sigue mi página, brother… Sigue mi página, Gabriel Fernández Real»): es intencional y el segundo lleva el gesto del índice; quitarlo rompería el gesto. Se queda.
  - Silencios de 1,66 s (0:20,3) y 1,58 s (0:39,5): se quedan (regla POV, decisión del Director).
  - Palabras de confianza baja de Whisper revisadas por energía: todas son voz real y bien dicha, sin cortes de palabra ni repeticiones.
- Volumen: fotogramas clave de Volumen › Nivel en el clip de A1 (rampa de 2 fotogramas en el valle entre frases). Ganancia = −4,5 dB − pico **estéreo** de la frase (se mide por canal: `volumen_frases.txt` mide en mono `-ac 1` y se queda corto; por eso algunas cifras difieren de la columna «ganancia»). **Compensación 0 dB** (el +3 dB del 055 no aparece en secuencias nuevas, comprobado por render).
- Limitador: **Limitador forzado** en la pista A1, Amplitud máxima −3 dB (valor interno 0,97; la escala es dB = 100·(n−1)), Amplificación de entrada 0 dB.
- Ganancias (desde origen → dB): 0 → −3,5 (interlocutor) · 4,533 → −0,4 · 9,7 → −4,1 · 11,867 → +0,5 · 21,933 → +2,3 · 32,3 → −3,0 · 34,767 → +4,5 · 36,133 → +4,2 · 39,633 → −3,0. 17 claves.
- **Verificado en render** (WAV de la secuencia): las 9 frases con pico en −4,5 dB; pico global −3,0 dB.
- **Marcadores (15)** (rojo = corte, amarillo = cifra, verde = clave, naranja = CTA): CORTE 1 inicio · gancho «¿Cuál es la mentira más grande del fitness?» · CIFRA cada 3 horas · cardio todos los días · CIFRA 2–3 comidas · CIFRA cardio 1 vez/semana · insulina · cortisol · empresarios/ejecutivos/profesionales · CIFRA alcohol 1 vez/semana · la mejor condición física · CTA 1 · CTA 2 · **GESTO CTA en 0:40:23 de secuencia (origen 0:41,77, f1223)** · CORTE 2 final.
- Frame de control en 0:40,8: gesto del índice visible, encuadre correcto.
- Dudas: handle exacto «Gabriel Fernández Real» para el botón (no está en el ADN).
- **2026-12-09 · Voz limpia (cortador):**
  - `03_RECURSOS/AUDIO/052_VOZ_LIMPIA_TOMA-1.wav` (Adobe Enhance Speech, 48 kHz 24 bits estéreo, 43,93 s) importada en el bin `01_REELS/052_MENTIRA-MAS-GRANDE-FITNESS/03_AUDIO`. Sincronía comprobada por correlación con el audio de la toma: desfase 0 ms.
  - **A1 = voz limpia**, mismo tramo de origen 1,000 → 43,000 s, en 0:00–0:42:00 de secuencia. **A2 = audio original de la toma, mismo tramo, pista silenciada** (no se borró; queda desvinculado del vídeo). V1 sin cambios.
  - Ganancias recalculadas sobre la voz limpia (picos estéreo por frase a −4,5 dB; Enhance ya iguala bastante las dos voces). Desde origen → dB: 0 → +1,9 · 4,533 → +6,0 · 9,7 → +0,4 · 11,867 → +1,2 · 21,933 → +3,5 · 32,267 → 0,0 · 34,767 → +6,8 · 36,1 → +7,9 · 39,633 → −0,4. 17 claves, rampas de 2 fotogramas en los valles (la voz limpia baja a −76/−87 dB entre frases: sin ruido de fondo en los empalmes).
    - «Simplemente…» (+6,8): el arranque de la frase (34,83–34,93) no está alineado por Whisper y es su pico real; se calculó con él.
    - Entre «metodología.» y «Sigue mi página…» hay una palabra sin alinear en 40,17–40,47 a nivel de la frase final; la frontera se deja en el silencio de 39,633.
  - Limitador forzado en A1 sin cambios (−3 dB, valor 0,97). Compensación 0 dB.
  - **Verificado en render** (WAV de control, no export de entrega): las 9 frases en −4,5 dB salvo «Simplemente sigue mi página, brother.» en −5,4; pico global −4,5 dB; −18,5 LUFS integrado (el nivel final a −14 LUFS lo pone After con el compresor).
  - Repaso del corte con la voz limpia: no hay muletillas («eh», «este»…) ni equivocaciones en la toma. Lo único recortable por ritmo son las pausas de 1,66 s (0:20,3) y 1,58 s (0:39,5) y el «Gabriel, Gabriel»; **siguen dentro**: CORRECCIONES (2026-12-07 · POV · cortador), en POV no se recorta el ritmo. **Confirmado por el Director el 2026-12-09** (su «ritmo ágil» no aplicaba; no hay regla nueva).
  - B-roll: pendiente de la lista revisada del 03 · B-ROLL. Nada exportado desde Premiere.
- **2026-12-09 · B-roll colocado en Premiere (cortador, lista v2 del 03):** pista **V2** de `052_MENTIRA-MAS-GRANDE-FITNESS_CORTES`, clips importados en el bin `04_BROLL`, etiqueta **verde (Forest)**, marcador cian con nombre y archivo en la entrada de cada uno. Proyecto guardado.
  | # | Secuencia | Clip | Tramo | Ajuste |
  |---|---|---|---|---|
  | B-ROLL 1 | 0:06,30–0:07,50 (f189–225, 36 f) | subclip `B1_CREED_cardio_0.3-1.5s` de `03_cardio_CREED_jordan-corriendo_PINTEREST.mp4` | 0,3–1,5 s, **solo vídeo** (no mete audio en A1/A2); acaba 0,9 s antes del fundido a Stallone (2,4 s) | Escala 187,5 = llena 1080×1920 (576×1024 de origen, se ve algo blando: pendiente de mejor calidad o IA) |
  | B-ROLL 2 | 0:26,90–0:28,20 (f807–846, 39 f) | `01b_alcohol_GATSBY-2013_dicaprio-brindis_FILMGRAB-25.jpg` (fotograma) | fijo | Escala 240 (800 px de alto → 1920), Posición x 780 → ventana centrada en x≈860 del original: entran la cara entera (los dos ojos) y la copa; se corta el borde izquierdo del vaso y la mano. El empuje en Z 100→108 % se hace en After |
  - **No colocados**, por orden del Director: la opcional 3 (Wolf of Wall Street), por la regla de una película cada 12–15 s, y la ventana glass de Gabriel brindando, porque la sustituye Gatsby.
  - Fotogramas de control a 0:06,9 y 0:27,5: llenan el cuadro, sin bordes.
  - Corrección interna: al volver a poner el audio original en A2 se había colado también su vídeo en V2 (duplicado de la toma). Ya está quitado; A2 sigue completo y silenciado.
  - **Listo para pasar a After** («Reemplazar con composición de After Effects»). Nada exportado desde Premiere.
- **2026-12-10 · B-ROLL 2 cambiado (cortador, orden del Director):** el editor rechaza las imágenes estáticas como B-roll, así que se quitó de V2 el fotograma de Gatsby. En su lugar, en el mismo hueco 0:26,90–0:28,20 (f807–846, 39 f), va el subclip `B2_GABRIEL_brindando_0.2-1.5s`:
  - **Fuente:** `03_RECURSOS_GABRIEL/03_BROLLS/LIFESTYLE/BRINDANDO/ed9c0e4aa51547af8434873f4ac0ccd0.MOV`, tramo 0,2–1,5 s (Gabriel acerca la copa y brinda). Es 1080×1920 a 20 fps, Rec.709 y sin audio.
  - **Colocación:** solo vídeo, escala 100. Etiqueta verde. Importado en `04_BROLL`.
  - **Marcador:** «B-ROLL 2 · Gabriel brindando · alcohol», con el archivo y el tramo.
  - **A1 y A2 intactos.** Proyecto guardado. No se exportó nada.
  - **Sin fotograma de control desde Premiere:** se quedó colgado después de guardar (el MCP dice «Premiere has not finished an ExtendScript call»). El tramo se comprobó en la fuente con ffmpeg.
  - ⚠️ **Choca con CORRECCIONES 2026-12-07** («B-roll propio: nunca manos ni cuerpos de otras personas»). En primer plano, a la izquierda, sale la mano de otra persona brindando, con pulsera y reloj, durante todo el tramo. Queda puesto por orden del Director; pendiente de que lo confirme.
## B-roll
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-1).
- 14 gráficos encima, sin sólidos: lista tachada "comer cada 3 h / cardio diario" (X en «forma») → check-list "2–3 comidas / cardio largo 1×/semana" → gráfica de línea insulina + picos de cortisol → chips "empresarios · ejecutivos · profesionales" → tarjeta de perfil IG → **CTA "Seguir @gabrielfernandezreal" encima del índice levantado (0:41:18–0:43:15, clic en 0:41:23; botón en x≈30 %, y≈23 %, sin tapar la cara)**.
- B-roll: solo 1 ventana glass pequeña con Gabriel brindando (`03_BROLLS/LIFESTYLE/BRINDANDO/ed9c0e4aa51547af8434873f4ac0ccd0.MOV`) en "cenas de negocio, alcohol". La toma no se corta.
- Subtítulos especiales: V5 "¿Cuál es la / MENTIRA MÁS GRANDE / del fitness?", V7 "3 horas", V3 "la mejor / CONDICIÓN FÍSICA", V3 con el handle.
- Iconos que faltan: reloj, caminadora, plato, avión (ver `04_PLANTILLAS/ICONOS/FALTANTES.md`). SFX: X, primer ✓ y clic del CTA.
- 2026-12-09 · curador-broll (03) · **B-roll v2** con las reglas del 09-12 (literal a la palabra, películas con criterio, banco de fuentes). Lista con TC de la secuencia de cortes en `PLAN_GRAFICOS_BROLL.md` § «v2». Clips en `03_RECURSOS/BROLL/`:
  - ⭐ 0:06,30–0:07,50 «cardio» → Creed, Michael B. Jordan corriendo (`03_cardio_CREED_…_PINTEREST.mp4`, tramo 0,3–1,5 s, 576×1024, blando: buscarlo mejor o hacerlo con IA).
  - ⭐ 0:26,89–0:28,20 «alcohol» → Gatsby 2013, DiCaprio levantando la copa (`01b_…_FILMGRAB-25.jpg`, 1920×800, fotograma con zoom). Sustituye la ventana de Gabriel brindando.
  - Opcional, 0:22,75–0:24,00 «empresarios, ejecutivos» → Wolf of Wall Street, DiCaprio con el micrófono (`02_…_CLIPCAFE.mp4`, tramo 2,0–3,25 s). Por defecto no: queda a 4 s de Gatsby.
  - «Cortisol»: sin película; se queda solo la gráfica. Iconos: emojis de Apple en glass (⏰ 🏃‍♂️ 🍽️ ✈️). Transiciones: flash normal de base, como mucho 1 negativo.
  - Yarn está bloqueado por Cloudflare. Las fuentes usadas son ClipCafe, FilmGrab y Pinterest.
## Montaje y motion
_Agente montajista-motion · 2026-12-07 · **v1 sin exportar** (solo frames de control; nada en la cola de render)._
- Proyecto: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/04_PROYECTOS/AE/052_MENTIRA-MAS-GRANDE-FITNESS_v1.aep` (AE 2026), carpetas de la casa (`00_COMP_FINAL … 99_SOLIDOS`; en 99 solo las fuentes de los null, ningún sólido en la comp).
- Comp `052_MAIN`: 1080×1920, 30 fps, 42,0 s. Base `A · TOMA-1 · tramo 1` = origen 1,000–43,000 → 0:00 (corte de Premiere, un tramo, escala 100). **Comp = origen − 1,0 s.**
- **Todo se rehace con** `04_PROYECTOS/AE/scripts/montar_052.jsx` (con `NUEVO_052 = false` rehace capas SUB/GFX/SFX/CAM en el proyecto abierto): lee `subs_052.json` (de `subs_052.py`), `graficos_052.jsx` y las librerías `04_PLANTILLAS/AE/scripts/gf_subs_lib.jsx`, `gf_glass_lib.jsx`, `gf_reel_setup.jsx`.

### Subtítulos (46 bloques, 52 capas `SUB · NN Vx · texto`)
- Helvetica Neue Medium 90 px, tracking −55, blanco, énfasis por escala, sombra sutil de la casa, motor GF «Subida larga» (marcador por palabra), sin SFX automático. Línea de subtítulos y = 880 (cintura: Gabriel está en plano medio-lejano, cara y≈450–720). Líneas ≤ 22 letras a 100 % para no pasar de 900 px.
- Especiales: V5 «¿Cuál es la / MENTIRA MÁS GRANDE / del fitness?» (0:01,3) · V7 «que tienes que comer cada / **3** horas» (0:03,6) · V3 «en la mejor / CONDICIÓN FÍSICA» (0:28,9) · V3 «Sigue mi página, / @gabrielfernandezreal» (0:40,1; el handle en vez de «Gabriel Fernández Real»). Resto V1.

### Gráficos encima (glass oscuro, nada a pantalla completa, cero sólidos)
| Comp | Gráfico | Dónde |
|---|---|---|
| 0:04,0–0:09,2 | Lista para tachar: «Comer cada 3 h» (0:04,0) + «Cardio todos los días» (0:06,3), huecos reloj / caminadora → **X roja en «forma» (0:08,36)** y salen | piscina izq. (x 90–570, y 1128–1354) |
| 0:10,9–0:15,4 | **Check-list** (PL_CHECKLIST_GLASS): 2–3 comidas al día ✓ (0:10,9) · Cardio largo · 1×/semana ✓ (0:13,5) | piscina izq. |
| 0:15,5–0:19,9 | Gráfica de línea en tarjeta oscura: «Sensibilidad a la insulina ↑» (línea cian que sube, 0:15,9) + «Picos de cortisol» (dientes rojos que se aplanan en «semana», 0:17,9–0:19,2) con `icono_cortisol.png` | piscina izq. |
| 0:22,75–0:25,3 | 3 chips glass Empresarios · Ejecutivos · Profesionales (palabra a palabra) + baldosa avión (hueco) en «viajando» | piscina izq. |
| 0:25,35–0:28,3 | **Ventana glass con B-roll propio** (Gabriel brindando, `03_BROLLS/LIFESTYLE/BRINDANDO/ed9c…MOV`, sin audio) + chip «1× por semana» (0:27,2) | arriba-izq. (x 95–395, y 130–750) |
| 0:28,95–0:32,0 | Barra de progreso glass «Condición física» que se llena (cian) | piscina izq. |
| 0:34,4–0:38,9 | Tarjeta de perfil IG (PL_CTA_SEGUIR_IG): foto, @gabrielfernandezreal, «Gabriel Fernández», botón Seguir | piscina izq. (x 90–750) |
| 0:40,44–0:42,0 | **CTA compacto encima del índice levantado**: entra a 0:40,44 y está quieto en el pico (0:40,77 = origen 0:41,77); el botón «Seguir» queda justo encima de la yema del dedo (≈ 462, 545); clic a 0:40,95 → «Siguiendo». Cara libre (tarjeta en x 90–490, el pelo empieza en x≈495) | arriba-izq., sobre la mano |
- Foto de perfil: `03_RECURSOS/GRAFICOS/perfil_gabriel_IMG_5130.png` (recorte cuadrado de `03_RECURSOS_GABRIEL/02_FOTOS/GABRIEL/IMG_5130.jpg`, de frente, sin el móvil delante).
- **Iconos pendientes** (hueco punteado + marcador «ICONO PENDIENTE: …»): reloj, caminadora, avión. Plato/caminadora de la check-list: apuntado como marcador en su null (no cabían en la fila sin pisar el texto).
- Sin cifras inventadas: la tarjeta de perfil no lleva seguidores.

### SFX (−15 dB, 3)
0:08,36 Negative Notification 04 (X) · 0:10,97 Positive 05 (primer ✓) · 0:40,95 Click Mouse (clic del CTA).

### Cámara
`CAM · 35mm` emparentada a `CAM · control` (null 3D), zoom solo en Z, ease 80 %: golpes suaves en MENTIRA (0:01,6–2,05), «forma» (0:08,2–8,55), CONDICIÓN FÍSICA (0:29,3–29,75) y empuje al CTA (0:40,2–42,0). Toma en 3D; subtítulos y gráficos en 2D. Motion blur apagado.

### Control
- Hoja: `04_PROYECTOS/AE/control_v1/052_v1_control_sheet.png` (+ `_0…_9`: 2,5 · 4,9 · 8,6 · 15,0 · 19,2 · 24,0 · 27,4 · 30,0 · 36,0 · 40,77 s).
- Revisado contra ESTILO: cara libre en todos (en 0:03,6 la línea pequeña del V7 va por debajo de la barbilla); márgenes 90 px laterales (MENTIRA MÁS GRANDE bajada a 92 %, CONDICIÓN FÍSICA a 110 %); gráficos fuera de la mano del que graba; ningún sólido; ningún gráfico pisa un subtítulo (gráficos por debajo de y≈1030 o arriba-izq.).
- 2026-12-07 · Director: hoja de control de la v1 **aprobada**. La ventana glass de B-roll (Gabriel brindando, 0:27 de comp) queda como **propuesta pendiente del visto bueno del editor**.
## Correcciones del editor
## Export

## Decisiones del Director · 2026-12-07 (mandan sobre lo de arriba)
- POV: **corte mínimo**. No se quitan silencios ni muletillas naturales; solo errores/arranques en falso y aire antes de la primera palabra y después de la última. Cortes al fotograma con `02_TRANSCRIPCION/TOMA-N/mapa_calor.txt` (valle de energía).
- Volumen: picos de voz entre −6 y −3 dB, dos voces igualadas → ganancia por frase en `02_TRANSCRIPCION/TOMA-N/volumen_frases.txt` (columna "ganancia"), limitador a −3 dB.
- Gráficos: formato `CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md` (pequeños, encima de la toma, sin sólidos). No rotular nombres de programas que no dice.
- Toma única (TOMA-1). Los silencios de 0:20,3 y 0:39,5 **se quedan** (regla POV).
- Gesto: Gabriel levanta el índice hacia arriba a 0:41,6–0:41,9 (pico 0:41,77) diciendo "sigue mi página, Gabriel Fernández Real" → tarjeta/botón **Seguir @gabrielfernandezreal** encima de su mano en ese instante.
- Volumen: el interlocutor ya está en rango; Gabriel necesita +2 a +4,5 dB en sus frases.

## Correcciones
- 2026-12-07 · Dynamic Link: la v1 se hizo en un .aep suelto (reconstruye el corte en After). Regla nueva: pasar la comp FINAL a Premiere por Dynamic Link (`NNN_SLUG_v1`). Pendiente de convertir.
- 2026-12-07 · Aplicada la regla «alargar la de arriba y apilar el remate» en las ★ que caben (ver `02_PRODUCCION/CANDIDATAS_APILAR_052-056.md`).

## v2 · Montaje en After con las reglas actuales (04 · MOTION, 2026-12-09/10) — SIN EXPORTAR
- **Proyecto:** `04_PROYECTOS/AE/052_MENTIRA-MAS-GRANDE-FITNESS_v2.aep` (Guardar como desde el v1; el v1 queda intacto). Comp `052_MAIN` 1080×1920, 30 fps, 42,0 s.
- **Por qué no Dynamic Link:** «Reemplazar con composición de After Effects» es un comando de interfaz de Premiere que no se puede lanzar por script (ni ExtendScript ni el MCP lo exponen). El .aep ya tenía el mismo corte que la secuencia `_CORTES` (un tramo, origen 1,000–43,000 → 0:00), así que se **remontó en el v2 con los mismos TC** leídos de Premiere:
  - **Voz:** `AUDIO · voz limpia (Enhance) · ganancias de Premiere` = `052_VOZ_LIMPIA_TOMA-1.wav` en −1,0 s, con las **17 claves de Volumen de A1 copiadas de Premiere** (Niveles de audio, lineales, +1,9 … −0,4 dB). El audio de la toma está apagado (capa sin borrar).
  - **B-roll 1:** `BROLL · 01 · cardio · CREED` 6,30–7,50 (clip 0,3–1,5 s), escala 187,5, sin audio.
  - **B-roll 2:** `BROLL · 02 · alcohol · GATSBY` 26,90–28,20, escala 240 → 259,2 (empuje 100→108 %, ease 40 %), posición x 780 (= Premiere 0,7222).
  - Si el editor quiere el enlace real, se hace a mano en Premiere sobre `_CORTES`; el contenido de After no cambia.
- **Transiciones (variadas, flash de base):** flash blanco 4 f con pico en el corte en 6,30 · 7,50 · 28,20; **un solo negativo** (capa de ajuste Invertir, 3 f) en la entrada de Gatsby 26,90.
- **Ventana de Gabriel brindando:** 6 capas `GFX · 05 ventana …` apagadas (sin borrar). El chip «1× por semana» también apagado: repetía el subtítulo «una vez por semana».
- **Textos recolocados por Gatsby:** «que toman alcohol» y «una vez por semana» bajan a y 1540 (sobre el esmoquin), fuera de la cara de DiCaprio; «y están» vuelve a 880 con la toma.
- **Subtítulos (guía §2.1 y casos):**
  - Sin comas ni puntos finales (13 bloques). «ejecutivos y» (acababa en «y») → «ejecutivos y profesionales» (23,33–24,30). «sigue mi página, / brother.» (0,30 s) → un bloque de 0,83 s. «Simplemente» y «y listo» ajustados a 0,40 s.
  - Preguntas partidas apiladas en un bloque con su ¿ ?: «¿Y qué debería hacer / entonces?», «¿cómo puedo / aprender más?»; «relacionado con / mi metodología» (no acaba en «con»). Línea de abajo a +78 px; «picos de cortisol» también.
  - **Gancho V5 en diagonal:** «¿Cuál es la» arriba-izq. (72 %), «MENTIRA MÁS GRANDE» 102,5 % (960 px), «del fitness?» abajo-der. (72 %).
  - **«3 horas» → caso 3.8:** «que tienes que / comer cada» (2 líneas 90 px, interlineado 76) + «3» al lado con el alto de las dos (203 %) + «horas» en la base.
  - V3 pegados y alineados a la izquierda: «Sigue mi página / @gabrielfernandezreal», «en la mejor / CONDICIÓN FÍSICA».
  - «cardio todos los días» acaba en 7,50 (último frame de Creed) y la siguiente entra ahí.
  - **Salida en los 49 subtítulos** (no tenían): `scripts/salidas_052.jsx` (copia de la del 056, expresión ligada al outPoint, 0,25 s). Los gráficos ya salían por su null de control.
- **Glass claro** en las 11 tarjetas (blanco frío 15 %, borde 38 %, brillo 9 %, sombra 28 %; desenfoque + «GF · cristal»). Gráfica: etiqueta de insulina en blanco y cortisol en ámbar (antes cian ilegible y rojo).
- **Emojis de Apple en glass real** (`03_RECURSOS/GRAFICOS/EMOJIS/apple_*.png`, 160 px, de iamcal/emoji-data): ⏰ «Comer cada 3 h», 🏃‍♂️ «Cardio todos los días» (círculo glass 72 px + desenfoque Fast Box Blur 18/3), ✈️ en la baldosa de «viajando» (48 % efectivo), 🍽️ y 🏃‍♂️ a la derecha de cada fila de la check-list (círculo 62 px, entran con su fila). La check-list se ensanchó a 700 px para que quepan. Las capas «ICONO PENDIENTE» quedan apagadas.
- **SFX (5, partes clave, −9 dB como en el 056 con la voz a −14):** impacto en MENTIRA (1,63), X en «forma» (8,37), primer ✓ (10,97), glitch en el negativo de Gatsby (26,84), clic del CTA (40,97).
- **Mezcla:** compresor de After en la voz (−16 dB, 3:1, knee 6, 6/440 ms, auto release off, makeup **+7,5**, límite −1). Música `MUSICA · 01 Epic Classic Violin Solo (a confirmar)` desde el segundo 1 del archivo, −21 dB y bajando hasta −25,8 desde 28 s porque la canción crece; fundidos de 0,2 s y 0,8 s.
  - Simulación con `scripts/mezcla_prueba_052.py` (ffmpeg, misma cadena): voz −14,0 LUFS (pico −1,0), música −35,8 LUFS integrada y **máx. −33,5 a corto plazo**, mezcla −14,0 LUFS. Archivos en `control_v2/audio/p2_*.wav`.
- **Hojas de control:** `04_PROYECTOS/AE/control_v2/052_v2_control_final_sheet.png` (16 frames), `b1_broll_sheet.png` (cortes y transiciones), `zoom_b4.png` (check-list y gráfica).
- **Pendiente / a decidir:**
  - Música: se usó la del 056 como cama provisional; falta que el editor elija la del 052.
  - Textos y gráficos siguen en 2D (como el v1 aprobado). La regla de «todo en 3D» con la cámara queda pendiente: se haría junto con revisar los golpes de cámara.
  - Las tarjetas «Comer cada 3 h / Cardio todos los días» repiten lo que dice el subtítulo a la vez (lista para tachar del plan). Se dejan; confirmar con el editor.
  - Creed sigue siendo el clip blando de Pinterest (576×1024).
- Nada exportado (ni desde Premiere ni desde After).

### v2b · Correcciones del Director (2026-12-10) — SIN EXPORTAR
- Líneas montadas separadas (14 px reales entre cajas de letra): «¿Y qué debería hacer / entonces?», «y no te da todos esos / picos de cortisol», «personas que están / VIAJANDO», «¿cómo puedo / aprender más?», «relacionado con / mi metodología», «Sigue mi página / @…», V5 y «en la mejor / CONDICIÓN FÍSICA».
- Revelado palabra a palabra: «GF · Movimiento» pasa de 1 s y 54 px a 0,3 s y 24 px en los 52 subtítulos (las últimas palabras ya no quedan más bajas).
- Particiones: «que tienes que comer / cada» + 3 + horas (caso 3.8, alineado a la derecha contra el 3); «cardio / todos los días» (V4, cardio grande); «una vez / por semana» en dos líneas; «una vez» sale junto (no queda «una» suelto).
- Datos repetidos: barra «Condición física» (7 capas) y chips Empresarios/Ejecutivos/Profesionales (12 capas) apagados; el ✈️ queda solo, bajo «viajando». La lista para tachar se queda (gag).
- Hoja: `04_PROYECTOS/AE/control_v2/052_v2c_control_sheet.png` (mismos 16 tiempos).

### v2c · Correcciones del EDITOR (2026-12-10) — SIN EXPORTAR
- **Seguir duplicado:** apagada la tarjeta «07 perfil IG» (34,37–38,9, 11 capas); queda solo el CTA final (40,43) con su clic.
- **Gancho V5:** «¿Cuál es la» con línea base a 5 px de la altura de mayúsculas de MENTIRA, la «C» alineada a su borde izquierdo (x 60) y el «¿» colgando (x 25). «del fitness?» con los ascendentes a 4 px de la línea base de MENTIRA, alineado a la derecha (1020).
- **B-roll 2:** Gatsby apagado. Nuevo `BROLL · 02 · alcohol · GABRIEL brindando (propio)` = `03_RECURSOS_GABRIEL/03_BROLLS/LIFESTYLE/BRINDANDO/ed9c0e4aa51547af8434873f4ac0ccd0.MOV`, clip 0,2–1,5 s (acerca la copa y brinda) en 26,90–28,20, pantalla completa 3D, empuje 104→110 %. Se mantienen el negativo de entrada, el glitch y el flash de salida. **Premiere V2 pendiente de cambiar (02 · CORTE).**
- **Lista ANTES/DESPUÉS:** 30 capas viejas apagadas (tachar 01 + checklist 02). Nueva tarjeta glass única `GFX · 01 lista antes-despues` (960×360, 15 capas, `scripts/lista_antes_despues_052.jsx`): sigue al subtítulo a 28 px por debajo; ⏰ «Comer cada 3 h» (4,0) y 🏃 «Cardio todos los días» (6,3); tachado rojo 8,37 / 8,49 con el SFX negativo; los ítems salen a 10,65 y la misma tarjeta pasa a 🍽️ «2–3 comidas al día» ✓ (10,93 / check 10,97 con su SFX) y 🏃 «Cardio largo · 1×/semana» ✓ (13,23 / 13,53). Sale a 15,4.
  - Nota: «mentira» solo se dice en el gancho (1,6 s), así que el tachado va al terminar la frase de los mitos («en forma», 8,37).
- Hoja: `04_PROYECTOS/AE/control_v2/052_v2d_control_sheet.png`.

### v2d · Lista según GUIA_GRAFICOS.md + caso 3.16 (2026-12-10) — SIN EXPORTAR
- Lista ANTES/DESPUÉS (`scripts/lista_guia_graficos_052.jsx`, 8 capas «extra»): glass **oscuro** (relleno 0,05/0,06/0,09 al 42 %, borde 30 %), mancha azul difusa dentro (mate de la tarjeta), barrido de luz al entrar (3,95–4,7), cada emoji dentro de un **círculo glass de 136 px** que sigue su entrada y salida, y pulso de la misma tarjeta al transformarse (10,65–10,99).
- Caso 3.16 en los V3: «Sigue mi página» y «en la mejor» con la línea base a 5 px de la altura de mayúsculas de la grande (antes 8 px entre cajas de letra).
- Hoja: `04_PROYECTOS/AE/control_v2/052_v2e_control_sheet.png`. Sin commit (lo lleva el Director).
- Pendiente según la guía (no pedido aún): gráfica insulina/cortisol todavía con recuadro y línea de cortisol ámbar en zigzag (la guía pide curva blanca con picos ámbar sin recuadro); ✈️ en baldosa de 119 px (pide 120–160).

## v2e / v2f · 2026-12-10 (04 · MOTION)
- **Tarjeta ANTES/DESPUÉS** con glass oscuro: relleno casi negro al 50 %, borde fino de luz y una mancha roja en ANTES que pasa a azul en DESPUÉS (10,65–10,95). El Director la aprobó en la v2e.
- **Círculos de los emojis:** van a 136 px y quedan dentro de la tarjeta, a unos 28 px del borde. Escala corregida en `scripts/lista_guia_graficos_052.jsx`.
- **Gráfica de insulina y cortisol:** rehecha según la guía con `scripts/grafica_cortisol_guia_052.jsx`.
  - Sin recuadro: las capas vidrio y desenfoque están apagadas.
  - La insulina es una curva blanca con brillo y un área suave debajo.
  - El cortisol es una curva ámbar con picos que se aplanan.
  - Mide 880 px de ancho, en caja con el texto y a 28 px por debajo del bloque.
  - Rótulos de 46 px con sombra suave.
- **Baldosa del ✈️:** 140 px, colocada a 28 px por debajo de «viajando».
- Hoja de control: `04_PROYECTOS/AE/control_v2/052_v2f_control_sheet.png`. No se ha exportado ni se ha hecho commit.

## v2f-b · 2026-12-10 (04 · MOTION): tamaño del editor + música
- **Tarjeta ANTES/DESPUÉS a la medida del editor** (`scripts/lista_tamano_editor_052.jsx`):
  - tamaño: 720×270 en pantalla, con el control al 75 %;
  - contenido: emoji de 80 px en círculo de 100 px, texto de 44 px con sombra suave y check de 50 px;
  - márgenes: unos 24 px por dentro;
  - posición: centrada y 28 px por debajo del subtítulo en cada tramo (centros 1149 / 1084 / 1114 / 1072 / 1150 / 1069).
- **Glass medio:** relleno negro al 28 % (tarjeta y círculos), borde de luz al 45 % y cristal a −10. El «brillo arriba» queda blanco al 6 %. A la mancha se le quitó «Repeat Edge Pixels» para que no tenga un corte duro.
- **Música:** 01 Stargazing (Slowed + Reverb), en lugar del violín del 056.
  - Arranca en el segundo 0 de la canción, porque el inicio no es silencio.
  - Niveles: −60 → −17,5 dB en 0,5 s; −17,5 hasta 13,5 s; rampa a −23 en 16,3 s (donde la canción sube); −22,5 / −23 hasta el final; fade out de 41,2 a 42 s.
  - Medida a corto plazo: la voz queda en −17/−20 LUFS y la música en −38/−39, unos 19 dB por debajo.
- **Mezcla de prueba**, solo voz y música con limitador: `05_EXPORTS/PRUEBAS/052_MEZCLA-PRUEBA_voz+Stargazing_v2f.wav` (I −18,5 LUFS). No lleva los SFX.
- Hoja de control: `04_PROYECTOS/AE/control_v2/052_v2f-b_control_sheet.png`. No se ha exportado ni se ha hecho commit.

## v2g · 2026-12-10 (04 · MOTION) — franjas, audio, gráfica en tarjeta, perfiles (parcial)
- **Franjas #FDD400**:
  - gancho «MENTIRA MÁS GRANDE»;
  - idea central «picos de cortisol»;
  - cierre «CONDICIÓN FÍSICA».
  Las vecinas se pusieron a 5 px (`franja_052.jsx`, `franja_vecinas_052.jsx`). Los SFX van en 17,87 y 29,40.
- **Audio**:
  - la voz se queda con su compresor de After (−16 / 3:1 / makeup 7,5), y medida con él da **−14 LUFS**;
  - la música sube unos 4,5 dB, con estas claves: 0:−60, 0,5:−13, 13,5:−13, 16,3:−18,5, 38:−18, 41,2:−18,5, 42:−60;
  - la música queda a −33/−35 a corto plazo, **17–21 dB por debajo de la voz**;
  - mezcla de prueba `05_EXPORTS/PRUEBAS/052_MEZCLA-PRUEBA_voz+Stargazing+SFX_v2g.wav`: I −13,9 LUFS, pico −1,5. `mezcla_prueba_052.py` ya emula el compresor.
- **Gráfica insulina/cortisol rehecha en una tarjeta glass** (`grafica_tarjeta_052.jsx`):
  - tarjeta de 720×380: negro al 28 %, desenfoque, borde de luz, esquinas de 40 y margen de 28;
  - título de 42 px, leyenda de 34 px con puntos, 4 guías al 10 % y línea base;
  - insulina: curva blanca de 7 px con área al 15 %;
  - cortisol: curva #F5A800 de 7 px con picos cada vez más bajos;
  - las dos curvas se dibujan con trim paths;
  - la tarjeta entra con barrido de luz y sale con escala y fundido, y está 28 px bajo el subtítulo o la franja: y 1143 → 1254 en 17,8 s;
  - la gráfica anterior queda **apagada**, sin borrar, y el ⚡ ya no aparece.
- **Perfiles**: el script está listo (`perfiles_052.jsx`), pero solo existe la baldosa ✈️. **Faltan los PNG de 👨‍💼, 💼 y 👔**: la descarga espera la aprobación del editor. El SFX suave de la primera baldosa va cuando estén.
- Corregido: al emparentar a un null escalado, After compensa la escala de los hijos. Los scripts los devuelven a 100.
- Hoja: `04_PROYECTOS/AE/control_v2/052_v2g_control_sheet.png`. No se exportó.

## v2g-b · 2026-12-10 (04 · MOTION) — antes/después rehecho y franjas medidas desde el borde
- **Posición FIJA** en los gráficos de varios bloques: el antes/después y el calendario arrancan en y 1015, 28 px bajo el subtítulo más bajo del tramo (≈987). La tarjeta de cortisol queda fija en y 1254, sin claves de posición.
- **ANTES · notificaciones** (`notif_calendario_052.jsx`):
  - 5 banners glass de 700×110 (negro 28 %, desenfoque, borde de luz):
    - «Alarma · 9:00 / 12:00 / 15:00 / 18:00 — Comer» entran en 4,0, 4,27, 4,5 y 4,73;
    - «Recordatorio — Cardio · todos los días» entra en 6,3;
  - texto: app a 28 px en gris, título a 38 px en blanco y «ahora» en gris;
  - cada banner cae 70 px con un rebote suave y se apila (separación de 12 px);
  - en 8,37 se agitan, se tachan en rojo #FF3B30 con trim y salen subiendo 90 px con un fundido de 8,78 a 9,4;
  - SFX: tono de notificación a −24 dB en 4,0 y 6,3.
- **DESPUÉS · calendario** (10,65–15,4):
  - tarjeta glass de 720×300, «Tu semana» a 40 px, columnas L–D a 30 px;
  - huecos para 2–3 comidas por día; los 🍽 se llenan de golpe con un pop en 11,27 («dos veces»);
  - en 14,17 («una vez a la semana») el S se ilumina en azul, con 🏃, check y el resto atenuado al 55 %;
  - entra y sale con escala y fundido.
- Apagadas sin borrar: las 21 capas de «GFX · 01 lista antes-despues» (la tarjeta anterior).
- **Franjas:** la tinta real de la línea pequeña (sourceRect, con descendentes y ascendentes) queda a 5 px del borde de la franja (`franja_vecinas_052.jsx`):
  - «¿Cuál es la» → y 772;
  - «del fitness?» → y 949;
  - «y no te da todos esos» → y 882;
  - «en la mejor» → y 752.
- Hoja final: `control_v2/052_v2g_control_sheet.png` (16 frames + zoom de los bordes de las 3 franjas + zoom de los banners y el calendario). No se exportó.

## v2h · 2026-12-10 (04 · MOTION) — correcciones del editor vía Director
- **Perfiles** (`perfiles_052.jsx`): ahora con los iconos de la casa de `04_PLANTILLAS/ICONOS`:
  - 16_maletin para empresarios y ejecutivos, 12_mentoria para profesionales y 10_avion para viajando;
  - baldosas glass de 110 px en posición FIJA (y 1179), cada una entra con su palabra;
  - SFX suave «Pop Sci-Fi Abrir 04» a −18 dB en 22,77.
- **SFX antiguos a −15 dB:** gancho, X negativo, check positivo, Gatsby glitch y clic del CTA (estaban a −9).
- **Franjas ajustadas a la frase** (`franja_052.jsx` con `fit:true`, lanzado desde `franja_ajustada_052.jsx`):
  - ancho = tinta + 20 px por lado; alto = mayúsculas + 6/6, más los descendentes;
  - las tildes asoman por encima: el mate sube 0,4 × el cuerpo de letra para no cortarlas;
  - la franja deja de ser 3D, porque el texto es 2D y la cámara la agrandaba ≈5 %;
  - tamaños: MENTIRA 873×69, picos 833×120, CONDICIÓN 861×83;
  - las líneas blancas quedan a 3 px del borde (tinta real) y alineadas al borde de la grande.
- **Diagonal V5** (`diagonal_hacer_052.jsx`): «¿Y qué debería» pequeña (72 %) / **HACER** (172 %, ×2,4) / «entonces?» pequeña.
  - El ¿ y el ? cuelgan fuera del borde y no hay aire entre las líneas.
  - Los tiempos palabra a palabra son los mismos: HACER es un duplicado de la 07 con su marcador.
  - No se encontraron más bloques con una palabra sola en la segunda línea.
- **Notificaciones** (`notif_calendario_052.jsx`): pila FIJA de 2 alto, con 2 visibles como máximo.
  - Cada una entra por abajo, sube a la ranura de arriba y la más vieja caduca (opacidad 0 y −40 px en 0,25 s).
  - Ritmo: 9:00 en 4,0 (comer), 12:00 en 4,27 (cada), 15:00 en 4,5 (3), 18:00 en 4,73 (horas) y Cardio en 6,3.
  - Al final quedan 18:00 y Cardio, que se agitan, se tachan en 8,37 y salen hacia arriba.
- La gráfica de cortisol y el calendario siguen fijos (y 1254 / 1165).
- Hoja: `control_v2/052_v2h_control_sheet_full.png` (16 frames + zoom de franjas, HACER, notificaciones/calendario y perfiles). No se exportó.
- v2h (2.ª parte, órdenes del Director):
  - Las 4 líneas blancas de las franjas vuelven a su `[pre_franja]` original. Distancias medidas a la franja ajustada:
    - «¿Cuál es la»: 18 px por encima;
    - «del fitness?»: pisa la franja 2 px;
    - «y no te da todos esos»: 16 px por encima;
    - «en la mejor»: pisa la franja 16 px.
  - El SFX positivo pasa a 14,17, cuando se ilumina el S.
  - Perfiles con 3 iconos distintos (maletín, mentoría y avión), sin repetir.
  - «viajando» (`viajando_hundido_052.jsx`):
    - máscara «hundido»: el borde inferior queda 10 px sobre la línea base, con calado de 30 px;
    - «personas que están» se alinea a su borde izquierdo, con la línea base 5 px sobre los puntos de la i y la j. Con la x-height los puntos chocaban con la línea pequeña.

## Export v1 · 2026-12-10 (04 · MOTION, con OK del Director)
- Últimos cambios antes de exportar:
  - perfiles con 4 iconos distintos (maletín «empresarios», 24_ejecutivo «ejecutivos», mentoría «profesionales», avión «viajando»);
  - calendario con 2 platos por día («comer DOS veces»), platos de 48 px;
  - líneas blancas de las franjas de nuevo a 3 px del borde, alineadas a la grande.
- Área de trabajo de 052_MAIN restablecida a 0–42 s: estaba en 4,13–29 y el primer render salió corto.
- aerender de AE 2026: «Best Settings» + «H.264 – Match Render Settings – 40 Mbps», 1260 frames en 28 s.
- ffmpeg: vídeo copiado sin recomprimir; audio −1,3 dB → limitador con sobremuestreo ×4 (límite 0,85) → AAC 320, faststart.
- Archivo: `05_EXPORTS/052_GABRIEL-FERNANDEZ_REEL_SEMANA-03_MENTIRA-MAS-GRANDE-FITNESS_v1.mp4` (semana 03 supuesta, como el 056: la ficha no la tenía).
- Comprobación (ffprobe + ebur128): 42,00 s · 1080×1920 · 30 fps · H.264 42,6 Mb/s · AAC 320 48 kHz estéreo · **−14,2 LUFS** · **true peak −1,4 dBTP**.
- Frames del mp4: `05_EXPORTS/PRUEBAS/052_v1_EXPORT_3frames.png` (calendario 14,4 · viajando + perfiles 24,95 · CONDICIÓN FÍSICA 29,85).
