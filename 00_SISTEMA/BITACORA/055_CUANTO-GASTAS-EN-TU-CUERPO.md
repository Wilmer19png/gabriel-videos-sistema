# 055 · CUANTO-GASTAS-EN-TU-CUERPO

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana: 03 (export v1, como el 056 · PENDIENTE de que la confirme el editor)
- Material: `02_PRODUCCION/055_POV_CUANTO-GASTAS-EN-TU-CUERPO/01_BRUTOS/`
  - 055_REEL_CUANTO-GASTAS-EN-TU-CUERPO_TOMA-1.MOV
  - 055_REEL_CUANTO-GASTAS-EN-TU-CUERPO_TOMA-2.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ · b-roll ☑ (plan) · montaje ☑ (v1, sin exportar) · revisión ☐ · export ☐

## Transcripción
- Rutas: `02_TRANSCRIPCION/TOMA-1/` y `TOMA-2/` (txt, json, SRT palabra y bloques, texto_subtitulos.txt) · notas: `02_TRANSCRIPCION/notas_transcripcion.md`.
- Tema: cuánto gasta Gabriel al mes en su cuerpo (análisis, gym, mentoría, terapias) frente a lo que la gente gasta en Mounjaro o cirugía; cierre "¿Tu salud tiene precio?".
- **Recomendada TOMA-2** (≈38–42 s tras cortes): única con el método (metabolismo reprogramado, balance hormonal, la base). TOMA-1 (≈26–30 s) no lo explica.
- Cortar en T2: arranque en falso "reprogramar mi tema…" (0:37,8–0:39,9) y "Gracias." final (probable alucinación de Whisper). Cifra distinta entre tomas (1,500 vs 2,000): no mezclar sin confirmar.
- Corregido sin tocar tiempos: Mounjaro, miles con coma, mayúsculas y puntuación de T2. Sin CTA en ninguna toma (pregunta abierta al editor).
## Corte
_Agente cortador · 2026-12-07 · TOMA-2 · POV = corte mínimo (no se tocaron silencios, muletillas ni pausas)._
- Premiere: `Project/Gabriel Videos.prproj` → bin `01_REELS/055_CUANTO-GASTAS-EN-TU-CUERPO/{01_BRUTOS,02_SECUENCIAS,03_AUDIO,04_BROLL}`; importada solo la TOMA-2 (en `01_BRUTOS`).
- Secuencia `055_CUANTO-GASTAS-EN-TU-CUERPO_CORTES` (en `02_SECUENCIAS`): 1080×1920, 30 fps, V1/A1. La toma (vertical, 59,94 fps) llena el cuadro a escala 100: no hizo falta escalar.
- **Duración final: 1645 f = 54,833 s (0:54:25).** Sin huecos (V1/A1: [0–1106][1106–1645]). Plan: `04_PROYECTOS/PR/plan_cortes.md`.

| Corte | Origen (s · fotograma 30 fps) | Secuencia | Motivo |
|---|---|---|---|
| 1 · inicio | entra en 0,833 (0:00:25) | 0:00:00 | 3 fotogramas antes de «Oye» (la voz arranca en 0:00:28; valle −48 dB) |
| 2 · error | quitado 37,700 (0:37:21) → 39,533 (0:39:16), 55 f | 0:36:26 | «reprogramar mi tema…» (ripple). Queda «Brother, mantener mi metabolismo reprogramado…» |
| 3 · final | sale en 57,500 (0:57:15) | 0:54:25 | 4 fotogramas después de «precio?» (la voz se apaga en 0:57:12) |

- **Punto de entrada del corte 2 movido de 37,78 a 37,70** (ver energía por fotograma): «Brother,» suena 37,17–37,43; silencio 37,43–37,73 (−46 dB); «re-» arranca en 37,73–37,77 (en 37,78 ya va −15 dB RMS). Cortar en 37,78 dejaba el principio de «re». Salida 39,533 confirmada (−49 dB; «Mantener» arranca en 39,90). Pausa natural resultante entre «Brother,» y «Mantener» ≈ 0,67 s. En el render de la secuencia, el empalme queda a −53 dB: sin clic.
- **"Gracias." final:** Whisper lo pone en 57,10–57,37, *encima* de «precio?»; después de 57,37 solo hay silencio (−50 dB): no existe en el audio. **2026-12-07 (Director): alucinación de Whisper → borrado** de `transcripcion.txt/.json`, `SUBTITULOS_BLOQUES.srt` y `SUBTITULOS_PALABRA.srt` de TOMA-2 (`texto_subtitulos.txt` ya no lo tenía) y **quitado el marcador DECIDIR** de la secuencia. Proyecto guardado.
- **Volumen** (fotogramas clave de Volumen › Nivel en los clips de A1, rampas de 2 fotogramas en el valle entre frases). Ganancia calculada sobre el pico estéreo de cada frase para dejarla en −4,5 dB (igual que la columna "ganancia" de `volumen_frases.txt`, recalculada en 3 tramos):
  | Desde (origen) | Frase | Ganancia |
  |---|---|---|
  | 0,833 | Oye, Gabriel… (interlocutor) | −3,1 |
  | 3,40 | Como unos 2,000 dólares | +5,5 (txt: +6,8; medido sin el final de «cuerpo?») |
  | 5,067 | ¿2,000 dólares? | −3,3 |
  | 6,267 | ¿En qué gastas tanto? | −1,6 |
  | 7,567 | Análisis de sangre | +2,7 |
  | 10,20 | mi gimnasio | −2,1 |
  | 12,233 | mentoría, terapias… | +0,8 |
  | 18,167 | ¿Y no te parece mucho? | −3,0 |
  | 19,867 | No, pero | +6,0 (txt: +6,7) |
  | 21,433 | la gente se gasta… Mounjaro | −2,4 |
  | 25,433 | Se gastan 10,000… en cirugía | −3,3 |
  | 28,80 | Y nada de eso mejora tu salud | −4,4 |
  | 32,467 | si no estás haciendo lo que yo hago | −2,0 |
  | 35,067 | ¿Y qué es lo que tú haces? | −3,9 |
  | 36,60 | Brother, | +8,5 (txt −1,2 era de la frase entera con «reprogramar»; «Brother» solo está a −13 dB) |
  | 39,533 | Mantener… empresario | −4,1 |
  | 52,967 | Además, brother… | −3,2 |
  | 55,70 | ¿Tú crees que tu salud tiene precio? | +5,0 |
  - **Desfase de +3 dB (se mantiene la compensación, decisión del Director):** el valor de cada fotograma clave es la ganancia de la tabla − 3 dB (p. ej. «Oye» = −6,1 dB, «Brother» = +5,5 dB).
  - Limitador: **Limitador forzado** en la pista A1 (efecto de pista), Amplitud máxima con valor interno 0,94 = **−6 dB** en realidad, Amplificación de entrada 0 dB.
  - **Origen del +3 dB (investigado con el 052, 2026-12-07):** (a) la escala de «Amplitud máxima» es dB = 100·(n−1): 0,94 = −6 dB y 0,97 = −3 dB (antes se creyó que 0,94 era −3); (b) con ajustes idénticos el 052 **no** tiene el +3 dB, así que es propio de la secuencia del 055 y está **después del limitador** (el render del 055 pasa de −6 y llega a −4,4): probablemente el fader/master de la pista o de la mezcla de esa secuencia, no comprobable por script. Resultado neto actual: picos en −4,5 dB y techo efectivo −3 dB, que es lo pedido, así que se deja tal cual. Si el editor toca la mezcla del 055, revisar el fader de A1/Master (debería estar en 0 dB) y entonces quitar la compensación y poner el limitador a 0,97.
- **Verificado en render** (WAV de la secuencia exportado desde Premiere): las 18 frases, de las dos voces, tienen el pico en −4,5 dB; pico global −4,4 dB → voces igualadas y dentro de −6/−3; el limitador solo actúa de seguridad.
- **Marcadores de secuencia** (rojo = corte, amarillo = cifra): 0:00:00 CORTE 1 · 0:03:13 CIFRA 2,000 $ al mes · 0:04:13 CIFRA ¿2,000 dólares? · 0:21:20 CIFRA 5,000–6,000 $ cada tres meses · 0:23:25 CIFRA Mounjaro · 0:25:13 CIFRA 10,000–15,000 $ en cirugía · 0:36:26 CORTE 2 · 0:54:14 CORTE 3 · final.
- Proyecto guardado. Frame de control a 0:02:00: encuadre vertical correcto.
- Dudas para el Director/editor: (1) fps 30 exacto con origen a 59,94: Premiere repite un fotograma cada ~33 s; si el editor prefiere 29,97, cambiar la secuencia antes del motion. (2) ~~Gracias~~ resuelto. (3) +3 dB: localizado en la secuencia del 055, después del limitador (arriba).
- **2026-12-10 · Voz limpia y fin del +3 dB (cortador):**
  - **Voz limpia:** `055_VOZ_LIMPIA_TOMA-2.wav` (ffmpeg) llegaba 25 ms tarde, así que se usa la copia alineada `055_VOZ_LIMPIA_TOMA-2_SINC.wav`.
  - **Pistas:** A1 lleva la voz limpia de los mismos dos tramos (0,833→37,700 y 39,533→57,500 de origen; secuencia 0–1106 y 1106–1645). A2 lleva el audio original, en una pista silenciada y sin borrar. V1 no cambia y V2 está vacía.
  - **Comprobado en render:** sincronía de 0,00 ms en los dos tramos.
  - **El corte no cambia:** 54,833 s, solo TOMA-2.
    - Con la voz limpia, los dos puntos del corte de «reprogramar mi tema…» caen en silencio: −52 dB en 37,70 y −58 dB en 39,53.
    - El «Gracias.» de Whisper no existe en el audio.
  - **+3 dB resuelto:**
    - Con los clips de voz limpia, el render salió exactamente 3 dB **por debajo** con la compensación de −3 (frases a −7,5 dB). El +3 venía del **clip de audio original de la toma**, probablemente de su ganancia o mapeo de canales, no de la secuencia.
    - Se quitó la compensación (0 dB) y el limitador pasó de 0,94 (−6 dB) a **0,97 (−3 dB)**, igual que en los demás reels.
  - **Ganancias recalculadas sobre la voz limpia.** Desde origen → dB: 0 → −2,0 · 3,8 → +0,1 · 3,967 → +2,4 · 4,9 → −1,5 · 6,267 → −2,2 · 8,467 → −1,9 · 10,833 → −3,0 · 12,967 → −1,2 · 14,533 → −2,2 · 17,333 → −3,0 · 20,467 → +1,0 · 21,0 → −3,0 · 37,1 → +2,5 («Brother,») · 39,533 → −3,0 · 55,7 → −0,7. Son 25 + 3 claves.
    - El chasquido de arranque de «Como unos 2,000» (3,87–3,93, pico −4,6) va aparte con +0,1 para que no pegue en el limitador.
  - **Render de control:** las 20 frases a −4,5 dB, salvo «en cirugía» a −5,1; pico global −4,1, −18,6 LUFS.
  - **Tiempos de la secuencia:** `02_TRANSCRIPCION/055_TIEMPOS_SECUENCIA.md`.
  - Proyecto guardado. Nada exportado. B-roll pendiente del plan del 03.
## B-roll
- **2026-12-10 · V2 en Premiere PENDIENTE (cortador):** Premiere se colgó (00:56, después de guardar el 053) y esta noche no se reabre. Según el Director, el 04 coloca el B-roll del 055 directamente en After con el plan del 03. **Mañana hay que sincronizar V2 en Premiere** (`055_CUANTO-GASTAS-EN-TU-CUERPO_CORTES`), con etiqueta verde y marcador cian. Notas del cortador para quien lo coloque:
  - **B1 · 10,10–11,36 (0:10:03–0:11:11):** `C3408.mp4` de 2,0 a 3,3 s. Es 4K rotado: escala 50 en 1080×1920, igual que en el 054. Está algo oscuro.
  - **B2 · 27,09–28,66 (0:27:03–0:28:20):** Doctor Strange. **Ojo: el clip cambia de plano a los 0,46 s.** De 0,00 a 0,46 sale otro cirujano con una mano desenfocada en primer plano. Recomendación: usar **de 0,50 a 2,07 s**, que dura lo mismo (1,57 s), es solo Cumberbatch y no pasa del límite de 2,4 s. El clip mide 1920×804: escala ≈238,8 y x ≈253 para centrar la cara (en After, ancla y posición equivalentes).
  - **B3 · 42,16–43,83 (0:42:05–0:43:25):** `IMG_6553.MOV` de 4,8 a 6,5 s. Es 4K vertical rotado: escala 50, llena el cuadro (Gabriel con la barra, comprobado con fotogramas).
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/055_POV_CUANTO-GASTAS-EN-TU-CUERPO/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-2 y, desde 0:39,53, también tras quitar 0:37,78–0:39,53).
- 12 gráficos encima, sobre la piscina a la derecha de Gabriel: contador $2,000/mes → 4 baldosas (análisis, gimnasio, mentoría, terapias) → barras comparativas Tú $2,000/mes · Mounjaro $5,000–6,000 cada 3 meses · Cirugía $10,000–15,000 → X en «nada» → check-list del método (metabolismo reprogramado, balance hormonal, envejecer con calidad, la base: entrenamiento + alimentación) → maletín "vida caótica de empresario" → etiqueta de precio con "?".
- B-roll: ninguno por defecto (opcional caminadora `03_BROLLS/ENTRENAMIENTO/CARDIO/CAMINADORA/C3413 (2).mov` en "cuidar mi base").
- Subtítulos especiales: V5 "GASTAS", V7 "2,000", V7 "15,000", V5 "TU SALUD" (o V12 "PRECIO").
- Iconos que faltan: tubo de sangre, mancuerna, mentoría, terapias, pluma inyectora, bisturí, plato, maletín, etiqueta de precio. Sin CTA. SFX: $2,000, $15,000, X, precio.
- 2026-12-10 · curador-broll (03) · **Plan v2** con las reglas del 10-12, en `03_RECURSOS/PLAN_GRAFICOS_BROLL.md` § «v2». Tiempos de la TOMA-2: comp = origen − 0,833 hasta 37,70, y − 2,667 desde 39,533.
  - **B-roll:** B1 propio, Gabriel en su gimnasio (10,94 «mi gimnasio», `C3408.mp4`), B2 FALTA (27,93 «cirugía») y B3 propio, peso muerto (44,83 «envejeciendo con calidad», `IMG_6553.MOV`).
  - **Gráficos:** G1–G6: contador $2,000/mes, fila 🩸🏋️‍♂️🧠🧘‍♂️, gastos tachados (Mounjaro y cirugía) → método con ✓, notificaciones «vida caótica», 🏷️?.
  - **Franjas:** CUERPO / MEJORA TU SALUD / PRECIO.
  - **Música:** 04 A good man with a broken heart.
- **B-roll que FALTA (este reel no se exporta sin él):** B2, a los 27,93 de la toma (1,6 s): quirófano o cirugía con un actor reconocido. Candidata *Face/Off* en ClipCafe, sin comprobar ni descargar: espera el OK del editor. Alternativa: IA. Mientras tanto, el 04 pone un sólido con un marcador.
## Montaje y motion
_Agente montajista-motion · 2026-12-07 · **v1 sin exportar** (solo frames de control; nada en la cola de render)._
- Proyecto: `02_PRODUCCION/055_POV_CUANTO-GASTAS-EN-TU-CUERPO/04_PROYECTOS/AE/055_CUANTO-GASTAS-EN-TU-CUERPO_v1.aep` (AE 2026). Carpetas `00_COMP_FINAL · 01_COMPS · 02_PRECOMPS · 03_PLANTILLAS · 04_FOOTAGE/{A-ROLL,B-ROLL,ROTO} · 05_GRAFICOS · 06_AUDIO/{SFX,MUSICA} · 99_SOLIDOS` (en 99 solo están las fuentes de los null; no hay ningún sólido en la comp).
- Comp `055_MAIN` (en 00_COMP_FINAL): 1080×1920, 30 fps, 54,833 s (1645 f). Base = TOMA-2 en dos capas sin escalar: `A · TOMA-2 · tramo 1` (origen 0,833–37,700 → 0:00–36,867) y `tramo 2` (origen 39,533–57,500 → 36,867–54,833). Audio de la toma encendido solo como referencia (el volumen bueno está en Premiere).
- **Se rehace todo con 3 scripts** (en orden) desde `04_PROYECTOS/AE/scripts/`: `subs_055.py` → `subs_055.json`; `subs_055.jsx` (subtítulos + roto); `graficos_055.jsx` (gráficos + SFX); `camara_055.jsx` (cámara; va el último porque pasa a 3D la toma y el roto).

### Subtítulos (41 bloques, 53 capas `SUB · NN Vx · texto`)
- Helvetica Neue Medium 90 px, tracking −55, blanco, un solo peso; énfasis por escala de capa; sombra «Sombra paralela para textos blancos sutil»; línea del pecho y = 1090. Marcador por palabra (tiempos de `02_TRANSCRIPCION/TOMA-2/transcripcion.json` reasignados al corte) y motor GF «Subida larga» (GF · Aparición de golpe + GF · Movimiento 54 px en 1 s, Retraso 0,12). **Sin SFX automático.** Sin «Gracias.».
- Reparto: 30 V1 (73 %) · V5 «¿cuánto / GASTAS / tú al mes en tu cuerpo?» (0:00,7) · V7 «como unos / **2,000** / dólares» con contador 0→2,000 (0:03,2) · V3 «¿Y no te parece / MUCHO?» (0:17,6) · V2 «Mounjaro.» (0:23,8) · V7 «se gastan 10,000, / **15,000** / dólares en cirugía» con contador 10,000→15,000 (0:25,1) · V3 «¿Y qué es lo que / TÚ HACES?» (0:34,5) · V5 «mantener mi / METABOLISMO / reprogramado,» (0:37,3) · V3 «con / CALIDAD» (0:43,0) · V4 «VIDA CAÓTICA / de empresario.» (0:48,3).
- **V12 detrás de Gabriel (roto):** «NADA» (entra a 0:29,2, cuando ya salió la tarjeta de barras; hasta 0:31,3) y «TU SALUD» (0:53,6–0:54,8). Mates RVM del plugin en `04_PROYECTOS/AE/ROTO/TOMA-2_B_1780-1930_mate.mov` y `TOMA-2_B_3369-3446_mate.mov`; capas `ROTO · persona` + `ROTO · mate` (mate luma) como las monta el módulo Rotoscopia.
  - ⚠ El script del plugin `biblioteca/roto/matting_rvm_recorte.py` **falla con el ffmpeg que trae instalado** (`-vsync` ya no existe → 0 fotogramas, mate vacío). Se usó una copia con `-fps_mode passthrough`. **Plugin parcheado el 07-12-2026** (copia `.bak` del original; ver PLUGIN_GF_ANIMACIONES.md).

### Gráficos encima (todo pequeño, glass oscuro + línea blanca, nada a pantalla completa, cero sólidos)
| Tiempo comp | Gráfico | Dónde |
|---|---|---|
| 0:03,75–0:17,7 | Cabecera glass **$2,000 /mes** con contador (0→2,000 hasta 0:04,1) | arriba-derecha (x 590–1010, y 300–445) |
| 0:07,7 · 0:10,1 · 0:12,2 · 0:13,8 → 0:17,7 | 4 baldosas glass con resplandor: Análisis (rojo) · Gimnasio (azul) · Mentoría (morado) · Terapias (cian) | rejilla 2×2 a la derecha, bajo la cabecera |
| 0:20,6–0:29,23 | Tarjeta de **barras**: Tú $2,000 /mes · Mounjaro $5,000–6,000 /3 meses (0:21,7) · Cirugía $10,000–15,000 con contador (0:25,1–0:26,1) | franja alta (y 220–510), por encima de la cabeza |
| 0:28,9 | **X roja** (2 trazos de forma, mismo dibujo que `PL_TACHAR_ITEMS_GLASS`) sobre Mounjaro y Cirugía; esas barras se apagan y la tarjeta sale en cuanto termina la X (0:29,23), antes de «NADA» | misma tarjeta |
| 0:37,6–0:47,9 | **Check-list** del método con sus palabras: Metabolismo reprogramado (0:37,8) · Balance hormonal (0:39,5, iconos testo + estrógeno) · Envejecer con calidad (0:42,2) · La base: entrenamiento y alimentación (0:44,9) + mini baldosas mancuerna (0:46,0) y plato (0:47,0) | franja alta |
| 0:48,3–0:50,7 | Baldosa «Empresario» (maletín) con resplandor ámbar | arriba-derecha |
| 0:54,1–0:54,8 | Etiqueta de precio en línea blanca con «?» que se balancea en «precio» | arriba-derecha |
- Plantillas: de `GF_PLANTILLAS.aep` se reutilizaron la baldosa de `PL_ICONOS_GLASS_GLOW_x4` (radio, desenfoque 40, resplandor del color del tema, sombra 80/12/36, entrada 0,33 s escala 85→100 + sube 40 px, salida 0,23 s; rehecha con capas de forma para no meter sólidos) y la capa X de `PL_TACHAR_ITEMS_GLASS`; iconos `icono_testo.png` / `icono_estro.png` de `04_PLANTILLAS/ICONOS`. La importación del .aep de plantillas se quitó del proyecto después (no queda ninguna comp PL_ sin usar). Fondo de tarjeta oscuro para leer el blanco sobre el cielo/valla.
- Plantillas nuevas que salen de aquí, **guardadas como comps en GF_PLANTILLAS.aep** (07-12-2026, apuntadas en 04_PLANTILLAS/INDICE.md): PL_CONTADOR_GLASS, PL_BARRAS_COMPARA_GLASS, PL_CHECKLIST_GLASS. El código vive en la librería `04_PLANTILLAS/AE/scripts/gf_glass_lib.jsx`.
- La taza `cafe_pocillo.png` no se usó: en el 055 no se habla de café.

### SFX (−15 dB, 4 en total)
0:04,0 caja registradora ($2,000) · 0:26,1 impacto grave (15,000) · 0:28,9 Negative Notification 04 (X en «nada») · 0:54,4 Pop Small Lid (precio). Capas `SFX ·` en 06_AUDIO/SFX.

### Cámara
`CAM · 35mm` (zoom 1600, sin DOF) emparentada a `CAM · control` (null 3D); zoom solo en Z del null, ease 80 %: empuje lento al gancho, golpes suaves en $2,000 (0:04,1), 15,000 (0:26,1) y «nada» (0:29,3), **salto de zoom en el corte de 0:36,867** (disimula el jump cut de «Brother,»), empuje final en «tu salud». Toma y roto en 3D; subtítulos y gráficos en 2D. **Motion blur apagado** en capas y comp (va al final).

### Control
- Frames: `04_PROYECTOS/AE/control_v1/055_v1_control_sheet.png` (+ `_0…_9`: 2,4 · 4,2 · 15,0 · 26,4 · 29,4 · 36,95 · 44,0 · 46,8 · 49,6 · 54,6 s).
- Ajuste del Director (07-12-2026): a 0:29,4 «NADA» se pisaba con la tarjeta de barras → X adelantada a 0:28,9, tarjeta fuera a 0:29,23, «NADA» a 0:29,2. Comprobado en `control_v1/055_fix_nada_sheet.png` (28,95 · 29,1 · 29,2 · 29,4) y en la hoja de control rehecha.
- Corrección técnica (montajista, 07-12-2026): al emparentar cada pieza al null de la tarjeta, AE compensaba la escala de entrada (85 %) y todo el glass salía al 117,6 % (la tarjeta de barras y la check-list llegaban a 11 px del borde, y la de $2,000 y las baldosas pasaban el margen derecho). Arreglado en `hijo()` (escala 100 tras emparentar) y reajustados tamaños: $2,000 en 440×160 a x 760 (96 px, «/mes» pegado a la cifra por expresión), baldosas a x 705/893, textos de la check-list 46 px, iconos testo/estro 80 px, mini baldosas 116 px. Todas las tarjetas quedan entre x 90 y 990.
- Revisado: cara libre en todos; márgenes 90 px laterales (corregido «NADA», que se salía a la derecha) y nada por debajo de y≈1210 (margen de 250 px abajo libre); cabecera $2,000 subida 28 px para no rozar el pelo en el golpe de zoom; ningún sólido ni gráfico a pantalla completa.

### Pendiente
- **Iconos** (cada hueco punteado lleva el marcador de capa «ICONO PENDIENTE: …»): tubo de sangre · mancuerna (×2: gimnasio y la base) · mentoría · terapias (genérico) · plato · maletín · etiqueta de precio jelly (ahora va en línea blanca). La pluma inyectora y el bisturí del plan no se pusieron (barras sin icono). Cuando lleguen a `04_PLANTILLAS/ICONOS/`, cambiar el hueco por el PNG.
- Guardar las 3 plantillas nuevas como `PL_` en GF_PLANTILLAS.aep y apuntarlas en `04_PLANTILLAS/INDICE.md`.
- Parchear el script de roto del plugin (`-vsync` → `-fps_mode passthrough`).
- La toma se interpreta a 59,913 fps (VFR del iPhone); deriva máx. ~1 fotograma al final respecto a Premiere (59,94). Si se nota en la revisión, conformar a 59,94.
- Antes del render: motion blur en capas + comp, revisión del editor.
- Nota: al abrir el proyecto había en After un editable de referencia (`05_REFERENCIAS/…/001_REEL_TRES-CAFES-EDAD/PROJECTS/AE/02_REEL_GABRIEL_AE2026.aep`) con cambios sin guardar; no se tocó el original: esos cambios quedaron en `…/02_REEL_GABRIEL_AE2026_cambios-sin-guardar_2026-12-07.aep`.
## Correcciones del editor
## Export

## Decisiones del Director · 2026-12-07 (mandan sobre lo de arriba)
- POV: **corte mínimo**. No se quitan silencios ni muletillas naturales; solo errores/arranques en falso y aire antes de la primera palabra y después de la última. Cortes al fotograma con `02_TRANSCRIPCION/TOMA-N/mapa_calor.txt` (valle de energía).
- Volumen: picos de voz entre −6 y −3 dB, dos voces igualadas → ganancia por frase en `02_TRANSCRIPCION/TOMA-N/volumen_frases.txt` (columna "ganancia"), limitador a −3 dB.
- Gráficos: formato `CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md` (pequeños, encima de la toma, sin sólidos). No rotular nombres de programas que no dice.
- **TOMA-2.** Único corte: la equivocación "reprogramar mi tema…" → quitar de **0:37,78** (inicio de «reprogramar», confirmar de oído: «Brother,» tiene confianza 0,09 y su final se solapa) a **0:39,53** (valle −54,5 dB antes de «Mantener», fotograma 0:39:16). Queda "Brother, mantener mi metabolismo reprogramado…".
- Volumen: el interlocutor está en −1 a −3 dB; las frases de Gabriel a 0:04,0, 0:20,6 y 0:55,9 piden +5 a +7 dB. "Gracias." final (0:57,3) muy bajo (+16 dB) — decidir si se queda.

## Correcciones
- 2026-12-07 · Dynamic Link: la v1 se hizo en un .aep suelto (reconstruye el corte en After). Regla nueva: pasar la comp FINAL a Premiere por Dynamic Link (`NNN_SLUG_v1`). Pendiente de convertir.
- 2026-12-07 · Aplicada la regla «alargar la de arriba y apilar el remate» en las ★ que caben (ver `02_PRODUCCION/CANDIDATAS_APILAR_052-056.md`).
- 2026-12-10 · curador-broll · **B2 resuelto:** Doctor Strange (2016), Cumberbatch en el quirófano (`03_RECURSOS/BROLL/02_cirugia_DOCTOR-STRANGE-2016_…_CLIPCAFE.mp4`, 0,50–2,07 s). *Face/Off* descartada. Ya no FALTA nada de B-roll en el 055.

## v2 · Montaje con las reglas del 2026-12-10 (04 · MOTION)
- **Proyecto:** `04_PROYECTOS/AE/055_CUANTO-GASTAS-EN-TU-CUERPO_v2.aep`, hecho con «Guardar como» desde la v1, que queda intacta.
  - Comp `055_MAIN`, 54,83 s, en dos tramos: comp = origen − 0,833 hasta 37,70, y comp = origen − 2,667 desde 39,533.
  - Los 82 gráficos y SFX de la v1 quedan apagados, sin borrar.
- **Voz** (`scripts/audio_broll_055.jsx`): `055_VOZ_LIMPIA_TOMA-2_SINC.wav` en los dos tramos, con las ganancias de la ficha (25 + 3 claves) y el compresor de la casa. El audio de la toma queda apagado.
- **B-roll** (`audio_broll_055.jsx`): montado directamente en After con el plan del 03, porque Premiere se colgó y V2 sigue sin sincronizar.
  - B1 10,10–11,37: C3408, 2,0 s, escala 50, con brillo.
  - B2 27,10–28,67: Doctor Strange de **0,50 a 2,07 s**, escala 238,8, x 253, centrado en la cara.
  - B3 42,17–43,83: IMG_6553, 4,8 s, escala 50.
  - Flash de 4 f en cada corte y un solo negativo, en la entrada de B2.
- **Subtítulos** (`subs_055.py` v2, ahora con la librería común `gf_subs`; la v1 queda en `subs_055_v1.*`): 36 bloques (27 V1, 9 V3).
  - Sin comas ni puntos.
  - Partidos en dos los bloques que se salían del margen o pasaban de 1,5 s: «mentoría / terapias», «Se gastan 10,000 / 15,000 dólares» y «chequear mi / balance hormonal».
  - Los V3 llevan la pequeña ENCIMA de la grande, alineada a su borde izquierdo (`diagramar_055.jsx`).
  - Franjas ajustadas (`franja_055.jsx`): CUERPO 704×121, MEJORA TU SALUD 898×84 y PRECIO 631×121.
  - Sin roto: NADA y TU SALUD de la v1 pasan a la franja MEJORA TU SALUD.
- **Gráficos** (`graficos_v2_055.jsx`): uno a la vez, en posición fija (borde de arriba en y 1140, porque la tinta más baja de los subtítulos está en 1108) y en glass.
  - G1 contador «$2,000 /mes»: cuenta desde 3,44, da un pulso en 4,42 y lleva SFX.
  - G2 fila de 4 baldosas con palabra (Análisis, Gimnasio, Mentoría, Terapias), que entran una a una. Se queda encima de B1.
  - G3 gastos (Mounjaro $5,000–6,000 / 3 meses, Cirugía $10,000–15,000): sale para B2, vuelve en 28,66 y se tacha en rojo en 29,89, con SFX. Sin jeringas.
  - G4 método ✓ (Metabolismo, Hormonas, Envejecer bien, La base), con SFX en el último ✓.
  - G5 notificaciones (Reunión, Vuelo, Llamada): máximo 2 visibles, la de abajo caduca.
  - **G6 🏷️? no se monta:** los últimos 2 s son de la tarjeta Seguir, y PRECIO ya lleva franja.
- **CTA:** la tarjeta Seguir del 052 sale UNA vez, de 52,83 al final, con clic en 53,8 (`cta_055.jsx`).
- **Música:** 04 A Good Man With A Broken Heart (LoVibe) a −25 dB. Viene a −8,9 LUFS, así que queda unos 19 dB bajo la voz. Fades de 0,5 s y 0,9 s.
- **Salidas:** 0,25 s (`salidas_055.jsx`).
- **Hoja:** `control_v2/055_v2_control_sheet.png`.
- **Pendiente:** sincronizar V2 en Premiere, cuando se pueda (lo hace el 02). Sin export hasta que el Director lo pida.
- **2026-12-10 · APROBADO por el Director y EXPORTADO:**
  - G6 se queda fuera y el CTA va al final.
  - La música sube a **−23 dB**, porque la mezcla daba −16,5 LUFS.
  - Export: `05_EXPORTS/055_GABRIEL-FERNANDEZ_REEL_SEMANA-03_CUANTO-GASTAS-EN-TU-CUERPO_v1.mp4`.
    - 54,83 s, 1080×1920, 30 fps, H.264 a 42,1 Mb/s, AAC 48 kHz a 320k.
    - **−14,2 LUFS**, LRA 4,0 y pico −1,4 dBTP. El render bruto daba −16,5, así que se subió +2,4 dB y se pasó por el limitador de la casa.
  - El primer aerender falló al empezar («unexpected error», Error Code 1). Se borró ese archivo y el segundo intento salió bien.
  - Frames del mp4 comprobados en 4,7, 27,8, 30,4 y 54,0.
  - La semana 03 está PENDIENTE de que la confirme el editor.
