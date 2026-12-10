# 054 · ESPOSA-NO-ME-DEJA-TESTO

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana: 03 (export v1, como el 056 · PENDIENTE de que la confirme el editor)
- Material: `02_PRODUCCION/054_POV_ESPOSA-NO-ME-DEJA-TESTO/01_BRUTOS/`
  - 054_REEL_ESPOSA-NO-ME-DEJA-TESTO_TOMA-1.MOV
  - 054_REEL_ESPOSA-NO-ME-DEJA-TESTO_TOMA-2.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ · b-roll ☑ (plan) · montaje ☑ (v1, sin exportar) · revisión ☐ · export ☐

## Transcripción
- 2026-12-07 · `02_TRANSCRIPCION/TOMA-1/` (≈43 s netos) y `TOMA-2/` (≈60 s): txt, json, SRT palabra/bloques, texto_subtitulos.txt. Notas: `02_TRANSCRIPCION/notas_transcripcion.md`.
- Corregido sin tocar tiempos: "texto"→"testo" (ambas), "líbido"→"libido", mayúsculas y signos de T2. Verificar de oído T2 0:24,4 ("Ve a este" ≈ "Ve, hazte análisis de sangre").
- Recomendación: mezcla T1 0:01,2–0:15,4 (gancho y golpe) + T2 0:19,7–0:35,6 + 0:38,9–0:44,7 + 0:56,3–1:05,8 (≈40 s). Alternativa: T1 sola sin la toma fallida final.
- Avisos: T1 "Yo te garantizo…" (promesa, ADN §10); "ponte el doble" es humor, no rotularlo como consejo; T1 0:50,9 "ahí me van a comer la…" fuera; **ninguna toma tiene CTA**.
## Corte
_Agente cortador · 2026-12-07 · **solo TOMA-2** (sin mezcla con la T1) · POV = corte mínimo._
- Premiere: bin `01_REELS/054_ESPOSA-NO-ME-DEJA-TESTO/{01_BRUTOS,02_SECUENCIAS,03_AUDIO,04_BROLL}` (solo la TOMA-2 importada; origen a 60 fps). Secuencia `054_ESPOSA-NO-ME-DEJA-TESTO_CORTES` (id 5067bf24-0897-486c-80bd-d1425231e1b7): 1080×1920, **30 fps exactos**, V1/A1, escala 100.
- **Un solo tramo, sin cortes intermedios:** origen 1,167 s (0:01:05) → 69,067 s (1:09:02, exclusivo). **Duración final 2037 f = 67,9 s (1:07:27).** Secuencia = origen − 1,167 s.
  - Inicio: 3 fotogramas antes de «Oye» (voz desde 0:01:08; valle −50 dB).
  - Final: 4 fotogramas tras «está.» (voz hasta 1:08:27).
- **Equivocaciones revisadas (ninguna cortada):**
  - «esto no significa, no te estoy diciendo: ve y ponte testosterona» (21,2–22,9 s): reformulación fluida, sin silencio entre las dos partes y con el mismo sentido → se oye como énfasis, no como error. Cortar «esto no significa» dejaría un salto de imagen en plano cercano.
  - «Ve a este análisis de sangre» (≈24,4 s): la transcripción dudaba («Ve, hazte…»); por energía es una frase continua y bien dicha. Subtítulo: verificar de oído la palabra exacta.
  - Cierre «Así que, [pausa 2,1 s] ahí está.»: se deja como cierre natural (regla POV). **Decisión del editor:** si prefiere quitar la pausa, se quitaría el silencio antes de «ahí está» (que arranca en ≈68,6 s de origen), midiendo el valle en `mapa_calor.txt`.
  - Palabras de confianza baja revisadas: voz real.
- Volumen: fotogramas clave de Volumen › Nivel en el clip de A1 (rampa de 2 fotogramas en el valle entre frases). Ganancia = −4,5 dB − pico **estéreo** de la frase (se mide por canal: `volumen_frases.txt` mide en mono `-ac 1` y se queda corto; por eso algunas cifras difieren de la columna «ganancia»). **Compensación 0 dB** (el +3 dB del 055 no aparece en secuencias nuevas, comprobado por render).
- Limitador: **Limitador forzado** en la pista A1, Amplitud máxima −3 dB (valor interno 0,97; la escala es dB = 100·(n−1)), Amplificación de entrada 0 dB.
- Ganancias (desde origen → dB): 0 → −3,1 · 5,0 → +5,8 · 6,5 → +2,8 · 8,7 → +2,7 · 17,067 → +5,3 · 19,367 → +2,8 · 21,133 → +8,6 · 23,367 → +1,6 · 25,867 → +2,4 · 31,867 → +2,8 · 35,867 → −2,2 · 38,8 → +3,0 · 39,3 → +2,9 · 41,333 → +8,7 («tu confianza baja» + «Te sientes más inseguro» unidas: no hay valle entre ellas) · 44,733 → −0,2 · 55,933 → +7,1 · 57,8 → +1,8 · 65,833 → +0,4 · 68,6 → +7,6. 37 claves.
  - La frontera de 44,733 no tiene silencio (fondo continuo a −27 dB): rampa de 2 fotogramas en el punto más bajo.
- **Verificado en render:** frases entre −4,5 y −4,7 dB de pico; pico global −3,0 dB.
- **Marcadores (19):** CORTE 1 · mi pareja no me deja · CIFRA el doble de la testo (humor, no rotular como consejo) · vengas a preguntarme · la principal razón · testosterona baja · no te estoy diciendo: ponte testosterona · análisis de sangre · arreglar tu base · amplificador · decisión opcional · hipogonadismo confirmado · tu confianza baja · te sientes más inseguro · un hombre inseguro · testosterona optimizada · mejores decisiones… · así que… ahí está (pausa) · CORTE 2.
- Frame de control: encuadre vertical correcto.
- **2026-12-10 · Corte con voz limpia (cortador):**
  - **Voz limpia:** `054_VOZ_LIMPIA_TOMA-2.wav` (ffmpeg) llegaba 25 ms tarde, así que se usa la copia alineada `054_VOZ_LIMPIA_TOMA-2_SINC.wav`.
  - **Pistas:** A1 lleva la voz limpia del tramo 1,167 → 69,067 s (f35–2072). A2 lleva el audio original de la TOMA-2, en una pista silenciada y sin borrar. V1 no cambia y V2 está vacía.
  - **Comprobado en render:** sincronía de 0,00 ms.
  - **El corte no cambia:** 2037 f = 67,9 s, solo TOMA-2, sin mezcla, por CORRECCIONES y la decisión del Director. Con la voz limpia no aparecen errores nuevos. La pausa de 2,1 s del cierre («Así que… ahí está») se queda, por la regla POV.
  - **Ganancias recalculadas** (pico estéreo por región a −4,5 dB). Desde origen → dB: 0 → −2,2 · 4,967 → +1,7 · 6,5 → +0,2 · 8,733 → −0,9 · 17,033 → +0,2 · 19,367 → −0,4 · 21,0 → +1,2 · 23,4 → −1,2 · 33,233 → −3,0 · 38,6 → −1,7 · 39,767 → −1,3 · 41,267 → +0,7 · 43,733 → −2,4 · 55,3 → −0,2 · 57,833 → −1,7 · 65,9 → −2,3 · 66,733 → −3,0. 33 claves.
    - Entre 41,6 y 44,8 s queda un fondo continuo de ≈ −29 dB y no hay silencio. «Tu confianza baja» y «Te sientes más inseguro» comparten región: sus picos son −5,2 y −5,6, que quedan en −4,5 y −4,9.
  - **Render de control:** todas las regiones a −4,5 dB, pico global −4,5, −18,4 LUFS. Limitador a −3 dB, compensación 0.
  - **Tiempos de la secuencia:** `02_TRANSCRIPCION/054_TIEMPOS_SECUENCIA.md`.
  - Proyecto guardado. Nada exportado. B-roll pendiente del 03.
## B-roll
- **2026-12-10 · B-roll en V2 (cortador, plan del 03):**
  - Sólido de marcador `00_FALTA_solido_1080x1920.png` (magenta, en `03_RECURSOS/BROLL`), etiqueta mandarina, marcador rojo:
    - B1 · 0:12:02–0:13:19 (f362–409): «FALTA B1 · película: su mujer le dice no y él reacciona resignado». No se encontró.
  - Clips reales, etiqueta verde, marcador cian, todos como subclip solo vídeo. Los tres llenan 9:16, comprobado con fotogramas:
    - B2 · 0:27:05–0:28:09 (f815–848): `C3408.mp4` 2,0–3,1 s, 4K rotado → escala 50. Algo oscuro: subir en After.
    - B3 · 0:41:06–0:43:12 (f1236–1302): Spider-Man 2 15,0–17,2 s, 720×1280 → escala 150.
    - B4 · 0:57:20–0:59:07 (f1730–1777): Wolf of Wall Street 13,0–14,6 s, 2592×1080 → escala 177,78, posición x 800: la ventana 9:16 sigue la cara de DiCaprio en todo el tramo.
  - El audio no cambia (A1 voz limpia, A2 original silenciado). Guardado, nada exportado.
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/054_POV_ESPOSA-NO-ME-DEJA-TESTO/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-2).
- 15 filas, plano cercano → gráficos sobre el pecho/vientre (camiseta negra) y laterales: burbuja de chat con la pregunta → medidor glass de testo que cae a BAJA → tarjeta tachada "Ponte testosterona" (sin jeringa) → lista 1 análisis de sangre / 2 arreglar tu base / 3 amplificador (opcional, salvo hipogonadismo confirmado) → gráfica testo y confianza cayendo → burbuja "escribiendo…" que se borra ("no te lo dice") → nodos inseguridad ⟵ testo baja → medidor sube a ÓPTIMA → check-list decisiones / confianza / arriesgado.
- B-roll: **ninguno** (plano cercano y gestual; el clip IA de laboratorio lleva logo RX). Descartadas las sugerencias de stock de la transcripción (cortarían la toma).
- Subtítulos especiales: V5 "TESTO" (gancho), V3 "PRINCIPAL RAZÓN", V12 "OPTIMIZADA", V5 "CUESTIONANDO".
- Iconos que faltan: tubo de sangre, mancuerna, plato. Nada de jeringas ni dosis. Sin CTA. SFX: aguja a BAJA y a ÓPTIMA.
- 2026-12-10 · curador-broll (03) · **Plan v2** con las reglas del 10-12, en `03_RECURSOS/PLAN_GRAFICOS_BROLL.md` § «v2». Tiempos de la TOMA-2 (comp = origen − 1,167).
  - **B-roll:** B1 FALTA (13,24 «tu esposa te dijo que no»), B2 propio, Gabriel con mancuernas (28,33 «arreglar tu base», `C3408.mp4`), B3 *Spider-Man 2*, mirada perdida (42,37 «inseguro») y B4 *Wolf of Wall Street*, DiCaprio señalando (58,84 «mejores decisiones»).
  - **Gráficos:** G1–G10: chat, medidor BAJA → ÓPTIMA, ANTES → DESPUÉS, 🔊, 🩺, gráfica en tarjeta glass, «escribiendo…», causa → efecto, 🚀.
  - **Franjas:** TESTO / AMPLIFICADOR / CUESTIONANDO.
  - **Música:** 03 Ethereal.
- **B-roll que FALTA (este reel no se exporta sin él):** B1, a los 13,24 de la toma (1,5 s): película con actor reconocido en la que su mujer le dice «no» y él reacciona resignado. No se encontró en ClipCafe por frase. Mientras tanto, el 04 pone un sólido con un marcador. Alternativa: IA (Higgsfield).
- Aviso: `ENTRENAMIENTO/EJERCICIOS-GENERALES/IMG_9260.MOV` es una mujer, no Gabriel. No usarlo.
## Montaje y motion
- 2026-12-07 · montajista-motion · **v1** en `04_PROYECTOS/AE/054_ESPOSA-NO-ME-DEJA-TESTO_v1.aep`, comp `054_MAIN` (1080×1920, 30 fps, 67,9 s). Solo TOMA-2, un tramo: origen 1,167–69,067 → comp 0 (comp = origen − 1,167). Sin render ni export.
- Scripts en `04_PROYECTOS/AE/scripts/`: `subs_054.py` (→ `subs_054.json`), `graficos_054.jsx`, `montar_054.jsx` (en After: `NUEVO_054 = true` crea el proyecto, `false` rehace SUB/GFX/SFX/CAM).
- Subtítulos: 58 bloques GF «Subida larga» (V1 54 · V5 2 · V3 1 · V12 1), línea en Y = 900 (pecho, camiseta negra; cara y≈250–660 libre).
  - V5 gancho «me quiero poner / **TESTO** / pero mi pareja no me deja».
  - V3 «es la / PRINCIPAL RAZÓN».
  - V12 «cuando tu testosterona está / **OPTIMIZADA**» (160 %, y 470), detrás de Gabriel con roto: mate RVM `ROTO/TOMA-2_B_3370-3500_mate.mov`.
  - V5 remate «tu esposa no te va a estar / CUESTIONANDO / las decisiones».
  - «ponte el doble de la testo» va en V1 normal, sin gráfico (humor).
- Gráficos glass abajo a la izquierda (centro 330, 1290; x 90–570), lejos de la mano del que graba (abajo-der.). Sin sólidos, sin jeringas ni dosis.
  1. Burbuja de chat (glow morado) con la pregunta, en «preguntarme» 11,0.
  2. **PL_MEDIDOR_GLASS (nuevo)**: arco BAJA–ÓPTIMA con icono testo; la aguja cae a BAJA en «baja» 19,12.
  3. Tarjeta «Ponte testosterona» tachada (PL_TACHAR) en 23,15.
  4. Lista numerada:
     - «1 Análisis de sangre» 24,71 → **ICONO PENDIENTE: tubo de análisis**;
     - «2 Arreglar tu base» 28,33 → **ICONO PENDIENTE: mancuerna + plato**;
     - «3 Amplificador» 30,51, con icono testo y la etiqueta «opcional» en 32,77;
     - nota «*salvo hipogonadismo confirmado» en 34,25.
  5. Gráfica reducida, sin tarjeta blanca: la línea Testosterona cae en 40,27, la de Confianza en 42,37 e «Inseguridad ↑» aparece en 44,23.
  6. Burbuja «escribiendo…» con tres puntos en «nota» 47,77; se borra sin enviar en «no te lo dice».
  7. Nodos: «Inseguridad · indecisión» ⟵ «Testo baja» (icono testo, glow rojo y flecha en 55,49).
  8. Vuelve el medidor y la aguja sube a ÓPTIMA en «optimizada» 57,20.
  9. Check-list: Mejores decisiones 59,12 · Más confianza 59,94 · Más arriesgado 60,78.
- SFX (−15 dB), solo en las dos agujas: BAJA en 19,12 y ÓPTIMA en 57,20 (origen).
- Cámara: null + cámara 35 mm, solo Z, easing; golpes suaves en TESTO, PRINCIPAL RAZÓN, «baja», OPTIMIZADA y CUESTIONANDO. Motion blur apagado.
- Sin CTA (no lo dice).
- Control: `control_v1/054_v1_control_sheet.png` (2 · 10,3 · 18,2 · 22,2 · 33,8 · 43,3 · 47,1 · 54,6 · 56,4 · 59,8 s de comp).
  - Revisado: cara libre, márgenes de IG, sin sólidos, sin solapes.
  - Corregido en la revisión: OPTIMIZADA se salía del margen (200 → 160 %); las etiquetas de la gráfica se pisaban y se repartieron.
- El medidor está escrito como función `medidor()` dentro de `graficos_054.jsx`. **Pendiente: subirlo a la librería y a GF_PLANTILLAS como PL_MEDIDOR_GLASS.**
- 2026-12-07 · Director: hoja de control de la v1 **aprobada**.
## Correcciones del editor
## Export

## Decisiones del Director · 2026-12-07 (mandan sobre lo de arriba)
- POV: **corte mínimo**. No se quitan silencios ni muletillas naturales; solo errores/arranques en falso y aire antes de la primera palabra y después de la última. Cortes al fotograma con `02_TRANSCRIPCION/TOMA-N/mapa_calor.txt` (valle de energía).
- Volumen: picos de voz entre −6 y −3 dB, dos voces igualadas → ganancia por frase en `02_TRANSCRIPCION/TOMA-N/volumen_frases.txt` (columna "ganancia"), limitador a −3 dB.
- Gráficos: formato `CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md` (pequeños, encima de la toma, sin sólidos). No rotular nombres de programas que no dice.
- **Solo TOMA-2** (se descarta la mezcla T1+T2 que propuso el transcriptor: el editor prefiere siempre la toma 2).
- Volumen: Gabriel necesita +2 a +9 dB por frase.

## Correcciones
- 2026-12-07 · Dynamic Link: la v1 se hizo en un .aep suelto (reconstruye el corte en After). Regla nueva: pasar la comp FINAL a Premiere por Dynamic Link (`NNN_SLUG_v1`). Pendiente de convertir.
- 2026-12-07 · Aplicada la regla «alargar la de arriba y apilar el remate» en las ★ que caben (ver `02_PRODUCCION/CANDIDATAS_APILAR_052-056.md`).

## v2 · Montaje con las reglas del 2026-12-10 (04 · MOTION) — SIN EXPORTAR (falta B1)
- **Proyecto:** `04_PROYECTOS/AE/054_ESPOSA-NO-ME-DEJA-TESTO_v2.aep`, hecho con «Guardar como» desde la v1, que queda intacta. Comp `054_MAIN`, 67,9 s; comp = origen − 1,167. Los gráficos y SFX de la v1 quedan apagados, sin borrar.
- **Voz y B-roll** (`scripts/audio_broll_054.jsx`):
  - Voz: `054_VOZ_LIMPIA_TOMA-2_SINC.wav` con las 17 ganancias del corte con voz limpia y el compresor de la casa. El audio de la toma queda apagado.
  - B1 12,07–13,63: **SÓLIDO magenta** con el marcador y el rótulo «FALTA B1 · esposa le dice que no (1,5 s)». El 06 todavía no ha dejado `01_esposa-dice-no_IA-HIGGSFIELD.mp4`.
  - B2 27,17–28,30: C3408 (2,0 s), escala 50, con brillo +18 porque el clip es oscuro.
  - B3 41,20–43,43: Spider-Man 2 (15,0 s), escala 150.
  - B4 57,67–59,23: Wolf of Wall Street (13,0 s), escala 177,8, x 800.
  - Los cuatro llevan empuje 100 → 104 %, flash de 4 f en cada corte y un solo negativo, en la entrada de B4.
- **Subtítulos** (`subs_054.py` v2; la v1 se guarda como `subs_054_v1.*`): 51 bloques.
  - Sin comas ni puntos.
  - Se unen los bloques de menos de 0,4 s: «tienes la testosterona baja», «Ve a este análisis de sangre», «Si tienes la testosterona baja», «tú tomas mejores decisiones» y «el doble de la testo entonces».
  - Sin palabras sueltas: «Al final es una / decisión opcional» va en dos líneas.
  - Diagramación (`diagramar_054.jsx`): V5 «me quiero poner / TESTO / pero mi pareja no me deja»; V3 «es la / PRINCIPAL RAZÓN»; V3 «y luego puedes usarla como / AMPLIFICADOR»; V5 «tu esposa no te va a estar / CUESTIONANDO / las decisiones» (CUESTIONANDO a 125 para que no se salga del margen). OPTIMIZADA (V12 con roto) queda como en la v1.
  - Franjas ajustadas (`franja_054.jsx`): TESTO 654×160, AMPLIFICADOR 910×102, CUESTIONANDO 857×92.
  - Salidas de 0,25 s (`salidas_054.jsx`).
- **Gráficos** (`graficos_v2_054.jsx`): uno a la vez, en POSICIÓN FIJA (borde de arriba en y 1030, porque la tinta más baja de los subtítulos está en 998) y en glass.
  - G1 chat «Mi esposa no me deja ponerme testo / ¿qué hago?».
  - G2 medidor que cae a BAJA en 17,96, con SFX.
  - G3 ANTES → DESPUÉS: ⚡ «Ponerte testo y ya», tachado en 21,69 con SFX; luego 🩸 «Análisis de sangre» ✓ y 🏋 «Arreglar tu base» ✓.
  - G4 baldosa con el icono de testo y «opcional» (31,61).
  - G5 baldosa médica con «Diagnóstico».
  - G6 gráfica «Testo y confianza» en tarjeta glass.
  - G7 «escribiendo…»: los puntos aparecen en 46,73 y se borran en 47,97.
  - G8 «Testo baja» → «Inseguro» → «Indeciso», con SFX en la última flecha.
  - G9 el medidor sube a ÓPTIMA en 56,04, con SFX.
  - G10 baldosa 🏃 «Arriesgado».
  - Iconos de la casa (testo, tubo, mancuerna, terapias, rayo, nube, cerebro; los negros pasados a blanco). Sin jeringas ni dosis.
- **CTA:** la tarjeta Seguir del 052 sale UNA vez, de 65,9 al final, con clic en 66,9 (`cta_054.jsx`).
- **Música:** 03 Ethereal (Sped Up) a −19 dB. Viene a −15 LUFS, así que queda en unos −34, unos 19 dB bajo la voz. Fades de 0,5 s y 0,9 s.
- **Hoja:** `control_v2/054_v2_control_sheet_full.png`. Sin export: falta B1.
- **2026-12-10 · Correcciones del Director sobre la hoja v2:**
  - **G4 (testo):** la baldosa de 110 px lleva su palabra, «Testo opcional», desde que entra. Así el icono no va nunca suelto.
  - **G7 «escribiendo…»:** QUITADO. Los «•••» iban sueltos y no aportaban.
  - **OPTIMIZADA:**
    - Antes era V12, arriba (y 470) y detrás del roto, y se leía «OP…ZADA».
    - Ahora es V3 en la zona normal: «cuando tu testosterona está» encima de «OPTIMIZADA» (140), SIN roto. Las capas de roto se borran.
  - Rehechos subtítulos, diagramación, franjas, gráficos, CTA y salidas. Comprobado con frames (29,2 · 30,9 · 47,3 · 57,0).
- **Estado: LISTO PARA EXPORTAR CUANDO LLEGUE B1** (`03_RECURSOS/BROLL/01_esposa-dice-no_IA-HIGGSFIELD.mp4`, que sustituye al sólido magenta de 12,07–13,63).
- **2026-12-10 · B1 colocado y EXPORTADO:**
  - **B1:** `03_RECURSOS/BROLL/01_esposa-dice-no_PINTEREST.mp4`, elegido por el editor en Pinterest. Es en blanco y negro: ella le riñe con el dedo en la calle.
    - Tramo de 8,5 a 10,06 s del clip, en 12,07–13,63, escala 150, solo vídeo, con los flashes de 4 f.
    - Sustituye al sólido; se borran el sólido, el rótulo y el marcador FALTA.
    - Comprobado con frames (12,15 · 12,8 · 13,5): se ven los dos.
  - **Export:** `05_EXPORTS/054_GABRIEL-FERNANDEZ_REEL_SEMANA-03_ESPOSA-NO-ME-DEJA-TESTO_v1.mp4`.
    - 67,9 s, 1080×1920, 30 fps, 42,0 Mb/s, AAC a 320k.
    - **−14,1 LUFS**, LRA 3,4 y pico −1,4 dBTP. El render bruto daba −15,5, así que se subió +1,4 dB y se pasó por el limitador.
  - Frames del mp4 comprobados en 12,8, 30,9, 57,2 y 67,2.
  - La semana 03 está pendiente de que la confirme el editor.
