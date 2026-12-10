# 053 · PAREJA-COMIDA-CHATARRA

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana: 03 (export v1, como el 056 · PENDIENTE de que la confirme el editor)
- Material: `02_PRODUCCION/053_POV_PAREJA-COMIDA-CHATARRA/01_BRUTOS/`
  - 053_REEL_PAREJA-COMIDA-CHATARRA_TOMA-1.MOV
  - 053_REEL_PAREJA-COMIDA-CHATARRA_TOMA-2.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ · b-roll ☑ · montaje ☑ (v2) · revisión ☑ (Director) · export ☑ (v1, 2026-12-10)

## Transcripción
- Archivos: `02_PRODUCCION/053_POV_PAREJA-COMIDA-CHATARRA/02_TRANSCRIPCION/TOMA-1/` y `TOMA-2/` (txt, json, SRT palabra/bloques, texto_subtitulos.txt) + `02_TRANSCRIPCION/notas_transcripcion.md`.
- Tema: POV, el seguidor dice que su pareja come chatarra y no lo deja seguir la dieta; Gabriel: "la culpa es tuya", lidera tú, y con el abdomen marcado "la pareja está dispareja".
- Recomendada: **TOMA-2 completa** (≈ 40 s, ≈ 34–35 s sin silencios; diálogo POV, remate limpio). TOMA-1 (≈ 27 s) termina con una frase rota; descartar.
- Corrección: T2 "arreglarla de ella" → "arreglar la de ella" (sin tocar tiempos). No hay CTA hablado.
- ADN: "de aquí a tres meses… abdomen marcado" roza "no prometer plazos": no destacar "3 meses" en pantalla.
## Corte
_Agente cortador · 2026-12-07 · TOMA-2 · POV = corte mínimo._
- Premiere: bin `01_REELS/053_PAREJA-COMIDA-CHATARRA/{01_BRUTOS,02_SECUENCIAS,03_AUDIO,04_BROLL}` (solo la TOMA-2 importada). Secuencia `053_PAREJA-COMIDA-CHATARRA_CORTES` (id 7e129ed5-d363-4cc6-83ee-21412a7989a7): 1080×1920, **30 fps exactos**, V1/A1, escala 100.
- **Un solo tramo, sin cortes intermedios:** origen 0,700 s (0:00:21) → 40,967 s (0:40:29, exclusivo). **Duración final 1208 f = 40,267 s (0:40:08).** Secuencia = origen − 0,700 s.
  - Inicio: 3 fotogramas antes de «Oye» (voz desde 0:00:24; valle −52 dB).
  - Final: 4 fotogramas tras «razón.» (voz hasta 0:40:24).
- **Equivocaciones revisadas (ninguna cortada):**
  - «yo… intento» (1,57–2,3 s): voz continua del interlocutor, sin silencio ni reinicio → titubeo natural, no error.
  - «Ahí hay [pausa 0,65 s] una pequeña pelea» (≈16,1–17,6 s): la pausa es de pensamiento, la frase sigue con la misma idea; no hay palabra rota. Ojo: Whisper desalinea «hay» (suena en 16,47–16,8), por eso parecía arranque en falso.
  - Palabras de confianza baja revisadas por energía: voz real, bien dicha.
- Volumen: fotogramas clave de Volumen › Nivel en el clip de A1 (rampa de 2 fotogramas en el valle entre frases). Ganancia = −4,5 dB − pico **estéreo** de la frase (se mide por canal: `volumen_frases.txt` mide en mono `-ac 1` y se queda corto; por eso algunas cifras difieren de la columna «ganancia»). **Compensación 0 dB** (el +3 dB del 055 no aparece en secuencias nuevas, comprobado por render).
- Limitador: **Limitador forzado** en la pista A1, Amplitud máxima −3 dB (valor interno 0,97; la escala es dB = 100·(n−1)), Amplificación de entrada 0 dB.
- Ganancias (desde origen → dB): 0 → −2,5 · 5,333 → +11,0 · 6,5 → −3,0 · 10,7 → +6,9 · 11,433 → −0,9 · 13,167 → +7,8 · 16,133 → +4,5 · 16,9 → +2,4 · 19,7 → +0,2 · 24,2 → +2,9 · 27,6 → +7,1 · 31,133 → −1,5 · 38,367 → +1,6. 25 claves.
  - Correcciones manuales: «Ahí hay» +4,5 (el script daba +12,6 por la desalineación de «hay»); frontera de 27,6 en el valle suave (−34,9 dB, sin silencio pleno); «Tú arreglas…» +7,1.
- **Verificado en render:** todas las frases (incluido el tramo completo de «Ahí hay») con pico en −4,5 dB.
- **Marcadores (14):** CORTE 1 · mi pareja no me deja · comida chatarra · la culpa es tuya · liderar mejor · más consistente · pequeña pelea · tienes que ganar tú · arreglas la tuya y la lideras · **CIFRA «de aquí a tres meses» (ADN: no destacar el plazo)** · abdomen marcado · la pareja está dispareja · la vas a inspirar · CORTE 2.
- Frame de control: encuadre vertical correcto.
- **2026-12-10 · Corte con voz limpia (cortador):**
  - **Voz limpia:** `03_RECURSOS/AUDIO/053_VOZ_LIMPIA_TOMA-2.wav` (limpieza local con ffmpeg) llegaba **25 ms tarde** respecto a la toma (medido por correlación; igual en las 6 voces limpias de 053–055). Se creó la copia alineada `053_VOZ_LIMPIA_TOMA-2_SINC.wav` (recortados 25 ms al principio, misma duración) y es la que se usa. El original no se tocó.
  - **Pistas:** A1 lleva la voz limpia del mismo tramo de origen, 0,700 → 40,967 s (f21–1229). A2 lleva el audio original de la toma, en una pista silenciada y sin borrar. V1 no cambia y V2 está vacía.
  - **Comprobado en render:** sincronía de 0,00 ms con la toma.
  - **El corte no cambia** (1208 f = 40,267 s, un solo tramo de la TOMA-2):
    - CORRECCIONES manda: «con TOMA-2 se usa siempre la TOMA-2, sin mezclar» y «en los POV no se recortan silencios ni pausas».
    - Con la voz limpia tampoco hay errores, tomas repetidas ni silencios fuera de lo natural. La pausa más larga es la de 0,65 s de «Ahí hay… una pequeña pelea».
    - La TOMA-1 no aporta ninguna frase mejor: acaba con una frase rota.
  - **Ganancias recalculadas sobre la voz limpia** (picos estéreo por frase a −4,5 dB; la limpieza ya iguala casi las dos voces):
    - Desde origen → dB: 0 → −0,2 · 5,333 → +6,7 · 6,0 → −1,2 · 10,7 → +1,5 · 11,433 → −1,8 · 13,133 → +2,4 · 16,1 → +0,8 · 17,4 → −0,7 · 19,9 → −0,5 · 24,2 → −0,3 · 27,833 → +1,5 · 31,133 → −2,9 · 38,333 → −1,8.
    - 25 claves. La frontera de 27,833 es el valle de un fotograma entre «tuya.» y «Tú arreglas».
    - El limitador forzado de A1 sigue en −3 dB (0,97). Compensación 0.
  - **Render de control** (WAV, no es la entrega): las 13 frases en −4,5 dB, incluido el «hay» que Whisper no alinea. Pico global −4,5 dB, −18,1 LUFS.
  - **Tiempos de la secuencia:** `02_TRANSCRIPCION/053_TIEMPOS_SECUENCIA.md` (cada frase con su entrada y salida en segundos y en TC de la secuencia).
  - Proyecto guardado. No se exportó nada desde Premiere. B-roll pendiente del plan del 03.
## B-roll
- **2026-12-10 · Sólidos de B1 y B2 sustituidos (cortador):** el Director descargó los clips y se usan los tramos del 03. Solo vídeo, etiqueta verde, marcadores renombrados a «B-ROLL B1/B2».
  - **B1 · 0:07:22–0:09:03:** Pulp Fiction de 24,1 a 25,5 s. El clip tiene bandas negras (imagen útil de 1920×816), así que va a escala 235,29 y x 1411, con Jackson y la hamburguesa en el centro.
  - **B2 · 0:19:22–0:21:09:** Rocky II de **9,33 a 10,90 s**, no de 9,4 a 11,0: en 10,927 hay un corte a un plano de Adrian. Escala 184,62 y x 1168, centrado en Rocky; del cinturón solo se ve un trozo al principio.
  - **Comprobado:** fotograma de B1 en Premiere; B2 simulado con ffmpeg con la misma escala y posición. El audio no cambia. Proyecto guardado (00:55), nada exportado.
  - **Premiere se colgó** al exportar más fotogramas de control, después del guardado. Hay que cerrarlo y reabrirlo.
- **2026-12-10 · B-roll en V2 (cortador, plan del 03):**
  - Sólido de marcador `00_FALTA_solido_1080x1920.png` (magenta, en `03_RECURSOS/BROLL`), etiqueta mandarina, marcador rojo:
    - B1 · 0:07:22–0:09:03 (f232–273): «FALTA B1 · Pulp Fiction, Jackson muerde la hamburguesa». En ClipCafe, sin descargar: espera el OK del editor.
    - B2 · 0:19:22–0:21:09 (f592–639): «FALTA B2 · Rocky II, Yo Adrian I did it». Mismo caso.
  - Clip real, etiqueta verde, marcador cian:
    - B3 · 0:33:19–0:34:24 (f1009–1044): `IMG_3947.MOV` 1,0–2,2 s, subclip solo vídeo `B3_053_GABRIEL_parrilla_1.0-2.2s`, escala 100. El clip es vertical rotado: llena 1080×1920 sin bordes, comprobado con fotograma.
  - El audio no cambia (A1 voz limpia, A2 original silenciado). Guardado, nada exportado.
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/053_POV_PAREJA-COMIDA-CHATARRA/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-2).
- 12 gráficos encima, sin sólidos: baldosa comida chatarra → check-list "liderar mejor / más consistente" → barra versus TÚ ⟷ ELLA (gana TÚ) → nodos TÚ → ELLA → tarjeta tachada "esperar a que ella cambie" → lista "1 arreglas la tuya / 2 la lideras" → balanza que se inclina en «dispareja» y se equilibra en «inspirar».
- B-roll: 1 ventana glass con Gabriel sin camiseta en la parrilla (`03_BROLLS/NUTRICION-Y-COMIDAS/PREPARANDO-COMIDA/IMG_3947.MOV`) en "abdomen marcado". La toma no se corta.
- Subtítulos especiales: V5 "MI PAREJA", V12 "TUYA" (detrás de Gabriel), V3 "ABDOMEN MARCADO", V3 "DISPAREJA". **"De aquí a tres meses" en V1 normal, sin cifra ni contador.**
- Icono que falta: hamburguesa/comida chatarra. Sin CTA (no inventar). SFX: «tuya», «ganar tú», «dispareja».
- 2026-12-10 · curador-broll (03) · **Plan v2** con las reglas del 10-12, en `03_RECURSOS/PLAN_GRAFICOS_BROLL.md` § «v2». Tiempos de la TOMA-2, que se pasan a la secuencia cuando corte el 02.
  - **B-roll:** B1 *Pulp Fiction* hamburguesa (8,42 «comida chatarra»), B2 *Rocky II* «Yo Adrian, I did it!» (20,43 «ganar tú») y B3 propio, Gabriel en la parrilla con el abdomen (34,34). Anula la ventana glass.
  - **Gráficos:** G1–G7: 👑, calendario «todos los días», barra versus, barras comparadas, ANTES → DESPUÉS, balanza dispareja → equilibrada. Nada en «tres meses».
  - **Franjas:** MI PAREJA / TUYA / DISPAREJA.
  - **Música:** 02 SLAY! (−5,3 LUFS, ganancia propia).
- **B-roll que FALTA (este reel no se exporta sin él):**
  - B1: *Pulp Fiction*, Jackson muerde la hamburguesa, 1,4 s. Encontrado en ClipCafe (`pulp-fiction-1994/this-is-a-tasty-burger/`), sin descargar: espera el OK del editor.
  - B2: *Rocky II*, «Yo Adrian, I did it!», 1,6 s. Encontrado en ClipCafe (`rocky-ii-1979/i-just-want-say-one-thing-my-wife-whos-home/`), sin descargar: espera el OK del editor.
  - Mientras tanto, el 04 pone un sólido con un marcador.
## Montaje y motion
- 2026-12-07 · montajista-motion · **v1** en `04_PROYECTOS/AE/053_PAREJA-COMIDA-CHATARRA_v1.aep`, comp `053_MAIN` (1080×1920, 30 fps, 40,27 s). TOMA-2, un tramo: origen 0,700–40,967 → comp 0 (comp = origen − 0,7). Sin render ni export.
- Scripts en `04_PROYECTOS/AE/scripts/`: `subs_053.py` (→ `subs_053.json`), `graficos_053.jsx`, `montar_053.jsx` (en After: `NUEVO_053 = true` crea el proyecto, `false` rehace SUB/GFX/SFX/CAM). Librerías comunes en `04_PLANTILLAS/AE/scripts/`.
- Subtítulos: 38 bloques GF «Subida larga» (V1 34 · V5 1 · V12 1 · V3 2), línea en Y = 1000 (pecho; cara y≈600–860 libre).
  - V5 «pero es que / MI PAREJA / no me deja»; V12 «pero la culpa es / **TUYA**» detrás de Gabriel con roto (mate RVM `ROTO/TOMA-2_B_660-735_mate.mov`, fotogramas 660–735 de la toma, ya con `-fps_mode passthrough`).
  - V3 «cuando tengas un / ABDOMEN MARCADO» (96 %, dentro de los 90 px) y V3 «que la pareja / está DISPAREJA» (104 %).
  - «de aquí a tres meses» va en V1 normal, en letra, **sin resaltar ni cifra** (Director).
- Gráficos glass encima de la toma, abajo-izq. sobre la piscina (centro 300, 1300; x 80–520), sin sólidos:
  1. baldosa «comida chatarra» 8,42 → **ICONO PENDIENTE: hamburguesa / comida chatarra** (hueco + marcador);
  2. check-list «Liderar mejor» 13,95 / «Ser más consistente» 15,31;
  3. barra versus TÚ ⟷ ELLA 17,51–21,17: forcejea en «pelea» y se llena a TÚ en «ganar» 20,43;
  4. nodos TÚ → ELLA 22,05–24,65, la flecha se dibuja en «es mejor para ella»;
  5. tarjeta «Esperar a que ella cambie» tachada con X roja (PL_TACHAR) en «arreglar» 27,19;
  6. lista numerada «1 Arreglas la tuya» 27,85 / «2 La lideras a ella» 28,99;
  7. ventana glass con B-roll propio (`PREPARANDO-COMIDA/IMG_3947.MOV`, 1,0–4,1 s del clip) a su derecha junto a la cabeza (x 744–980, y 268–668) en «abdomen marcado» 34,34;
  8. balanza TÚ / ELLA: se inclina en «dispareja» 37,56 y se equilibra en «inspirar» 39,76 (hasta el final).
- SFX clave (−15 dB): «tuya» 11,19 · «ganar tú» 20,43 · «dispareja» 37,56 (origen).
- Cámara: null + cámara 35 mm, solo Z, easing; golpes suaves en MI PAREJA, TUYA, «ganar», ABDOMEN y DISPAREJA. Motion blur apagado (va al final).
- Sin CTA (no lo dice).
- Control: `control_v1/053_v1_control_sheet.png` (3,3 · 8,2 · 10,8 · 15 · 19,5 · 23 · 26,7 · 29 · 34,3 · 38,3 s de comp).
  - Revisado: cara libre, márgenes de IG, sin sólidos, gráfico y subtítulo sin solaparse.
  - Corregido en la revisión: ABDOMEN MARCADO se salía del margen (112 → 96 %); las etiquetas de la balanza pisaban el brazo y se bajaron bajo los platillos.
- 2026-12-07 · Director: hoja de control de la v1 **aprobada**. La ventana glass de B-roll (parrilla, 0:34 de origen) queda como **propuesta pendiente del visto bueno del editor**.
## Correcciones del editor
## Export

## Decisiones del Director · 2026-12-07 (mandan sobre lo de arriba)
- POV: **corte mínimo**. No se quitan silencios ni muletillas naturales; solo errores/arranques en falso y aire antes de la primera palabra y después de la última. Cortes al fotograma con `02_TRANSCRIPCION/TOMA-N/mapa_calor.txt` (valle de energía).
- Volumen: picos de voz entre −6 y −3 dB, dos voces igualadas → ganancia por frase en `02_TRANSCRIPCION/TOMA-N/volumen_frases.txt` (columna "ganancia"), limitador a −3 dB.
- Gráficos: formato `CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md` (pequeños, encima de la toma, sin sólidos). No rotular nombres de programas que no dice.
- **TOMA-2.** Volumen: Gabriel necesita +2 a +11 dB por frase (0:05,4 es la más baja).

## Correcciones
- 2026-12-07 · Dynamic Link: la v1 se hizo en un .aep suelto (reconstruye el corte en After). Regla nueva: pasar la comp FINAL a Premiere por Dynamic Link (`NNN_SLUG_v1`). Pendiente de convertir.
- 2026-12-07 · Aplicada la regla «alargar la de arriba y apilar el remate» en las ★ que caben (ver `02_PRODUCCION/CANDIDATAS_APILAR_052-056.md`).
- 2026-12-10 · curador-broll · **B1 y B2 descargados** con el OK del editor: Pulp Fiction (24,1–25,5 s) y Rocky II (9,4–11,0 s), en `03_RECURSOS/BROLL/`. Ya no FALTA nada de B-roll en el 053.

## v2 · Montaje con las reglas del 2026-12-10 (04 · MOTION) — SIN EXPORTAR
- **Proyecto:** `04_PROYECTOS/AE/053_PAREJA-COMIDA-CHATARRA_v2.aep` (Guardar como desde el v1, que queda intacto). Comp `053_MAIN`, 40,27 s. Se monta en After con los TC de Premiere, igual que el 052: el Dynamic Link no se puede lanzar por script.
- **Voz y B-roll** (`scripts/audio_broll_053.jsx`):
  - Voz: `053_VOZ_LIMPIA_TOMA-2_SINC.wav` en −0,7 s con las 25 claves de ganancia de Premiere, más el compresor de la casa (−16 dB, 3:1, makeup +7,5, límite −1). El audio de la toma queda apagado.
  - B1 Pulp Fiction 7,73–9,13 (clip 24,1 s, escala 235,3, x 1411).
  - B2 Rocky II 19,73–21,30 (clip 9,33 s, escala 184,6, x 1168).
  - B3 Gabriel en la parrilla 33,63–34,80 (clip 1,0 s).
  - Los tres van a pantalla completa, con empuje 100 → 104 %.
  - Transiciones: flash de 4 f en cada corte; un solo negativo (3 f), en la entrada de B2.
  - La ventana glass de la v1 queda apagada.
- **Subtítulos** (`subs_053.py` v2; la v1 se guarda como `subs_053_v1.py/json`): 33 bloques.
  - Sin comas ni puntos.
  - Uniones: «Ah» va con «pero la culpa es», «Y ahí» con «te aseguro que», «comiendo comida chatarra» es un bloque y «que de aquí a tres meses» es otro.
  - Remates apilados: «tienes que ser más / consistente» y «es mejor para ella / que para ti».
  - Sin palabras sueltas en la segunda línea.
  - «GF · Movimiento» a 0,3 s y 24 px. Se cambió en la librería común `gf_subs_lib.jsx`, porque es regla general.
  - Salidas de 0,25 s (`salidas_053.jsx`).
- **Diagramación** (`diagramar_053.jsx`, medida sobre la tinta):
  - V5 en diagonal: «pero es que / MI PAREJA / no me deja».
  - La línea pequeña encima de la grande va alineada a su borde izquierdo, con la línea base a 4 px de las mayúsculas. Si tiene descendentes, manda su tinta.
  - Las líneas junto a una franja quedan a 3 px de su borde.
- **Franjas #FDD400** (`franja_053.jsx`, ajustadas a la frase y en 2D):
  - MI PAREJA 851×134;
  - TUYA 752×224, detrás de Gabriel con su roto;
  - DISPAREJA 841×128.
- **Gráficos** (`graficos_v2_053.jsx`): uno a la vez, en POSICIÓN FIJA (borde de arriba en y 1135, centrados), glass medio de unos 720 de ancho.
  - G1 👑 13,25–14,5: corona vectorial; no hay emoji de corona en casa.
  - G2 «Todos los días» 14,61–16,7: los 7 días se encienden con ✓ y suena un SFX en el último.
  - G3 medidor 💪 / 🍔 16,81–19,7: forcejea y gana 💪 en «ganar» (18,69).
  - G4 barras «Para ella» / «Para ti» 21,53–23,9: crecen en «mejor».
  - G5 ANTES → DESPUÉS 24,35–30,3: ⏰ «Esperar a que ella cambie», tachado en 26,95 con SFX; luego 🏋️ «Arreglas la tuya» ✓ y 💪 «La lideras» ✓.
  - G6–G7 balanza TÚ 💪 / ELLA 🍔 34,84–40,2: se inclina en «dispareja» y se equilibra en «inspirar»; 🍔 pasa a 🍽, porque no hay 🥗 en casa.
  - Iconos que faltan para el 06 (Higgsfield): corona y ensalada.
- **Música:** 02 SLAY! a −28 dB fijos (la canción va a unos −5 LUFS a corto plazo, así que queda en unos −33). Fade de 0 a 0,5 s y de 39,5 al final.
- **SFX (−15 dB):** TUYA (de la v1), B2 «ganar tú», último ✓ de G2, tachado de G5 y «dispareja».
- **Hoja:** `control_v2/053_v2_control_sheet_full.png` (16 frames + zoom de franjas y gráficos). Sin export ni commit.
- **Ajustes del Director (2026-12-10), antes del export:**
  - G1: la corona va en una baldosa glass de 110 px con «Liderar» debajo (borde de arriba en y 1135).
  - Arreglado un desplazamiento de −50 px en todos los gráficos G1–G7: el ancla del null de control estaba en [50, 50] y ahora va en [0, 0]. Quedan centrados en x 540.
  - CTA «Seguir»: no había ninguno. Se pone UNA vez, la tarjeta de perfil del 052 (`scripts/cta_053.jsx`, `G.ctaIG`), de 38,2 al final, bajo la balanza (y ≈ 1495–1645). El clic pasa a «Siguiendo» en 39,3, con SFX de clic a −15 dB.
  - Control: `control_v2/fix2_sheet.png` y `fixz.png`.

## Export
- 2026-12-10 · `05_EXPORTS/053_GABRIEL-FERNANDEZ_REEL_SEMANA-03_PAREJA-COMIDA-CHATARRA_v1.mp4` (aerender «Best Settings» + H.264 a 40 Mbps, comp 053_MAIN 0–40,27).
  - Audio: volumen +0,3 dB y alimiter 0,85 (sobremuestreo a 192 kHz), AAC a 320k, `+faststart`.
  - ffprobe: 40,27 s · 1080×1920 · 30 fps · H.264 a 42,4 Mb/s · AAC 48 kHz a 320k.
  - ebur128: **−14,1 LUFS** · LRA 3,4 · **true peak −1,3 dBTP**. En bruto daba −14,4 LUFS con pico 0,0.
  - Semana 03 pendiente de que la confirme el editor.
- **2026-12-10 · CTA solo (orden del Director: un gráfico a la vez):**
  - La balanza G6–G7 ahora sale en **38,1**, con su salida de 0,25 s. Antes llegaba a 40,2, así que su equilibrio en «inspirar» (39,06) ya no se ve.
  - La tarjeta Seguir entra **sola** en 38,13 y llega hasta el final, con el clic en 39,1. Va en la posición fija de los gráficos (cy 1210, borde de arriba ≈ y 1135); antes estaba en cy 1570.
  - El export v1 se rehace encima del archivo anterior.
- **PENDIENTE para mañana (Director, 2026-12-10):**
  - En «TUYA» (V12, detrás del roto), Gabriel tapa la U entera. Si es fácil, hay que mover o escalar TUYA para que tape como mucho una letra.
  - El v1 ya está exportado: NO se re-exporta hasta que el Director lo pida.
