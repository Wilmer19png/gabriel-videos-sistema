# 009 · PARA-QUIEN-NO-ES

- Tipo: CAMARA (formato webinar: Gabriel en estudio oscuro con taza; sólidos, bloques, flash, CTA a masterclass); es un AD (anuncio): CTA por confirmar
- Semana: por confirmar
- Material: `02_PRODUCCION/009_CAMARA_PARA-QUIEN-NO-ES/01_BRUTOS/` — 1 toma (AD), exterior con camiseta blanca (8K vertical 4320×7680, 25 fps, HEVC; intermedio 2160×3840 ProRes LT en `01_BRUTOS/2160/`)
- Duración bruta: 1:52
- Estado: ingesta ☑ · transcripción ☑ · corte ☐ · b-roll ☐ · montaje ☐ · revisión ☐ · export ☐
- Referencias del formato: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/` + artefacto «Formato webinar: catálogo de lo nuevo» (https://claude.ai/artifact/GVVBGcStY3pAF5k2M5z3qo)
- Reglas del formato: curva de cámara arranque rápido + cola larga (CORRECCIONES 2026-12-11); comp y export a 1080×1920.

## Transcripción
- Archivos: `02_PRODUCCION/009_CAMARA_PARA-QUIEN-NO-ES/02_TRANSCRIPCION/TOMA-1/` (txt, json, SRT, texto_subtitulos, mapa_calor) + `02_TRANSCRIPCION/notas_transcripcion.md`. Transcrito del WAV original.
- AD: «Espera, espera, espera. Esto no es para todos los empresarios mayores de 40» → para quién no es (30 libras en un mes, algo mágico, menos de 3 h a la semana) → para quién sí → «no es un truco, es un sistema» (base, medir, ajustar; analogía con la empresa) → 3 cosas → clic en el enlace. Versión recomendada ≈ 56 s.
- Cortes: quitar la preparación (0:00–0:39,2) y la charla «¿Salí en los perros?… ¿Dónde ponés?» (1:38,1–1:42,65); apretar las pausas de ~3 s de la lista de 3 cosas.
- CTA: **sin palabra para comentar** (clic en el enlace, en 1:05 y 1:42,7) · domingo, 6 de la tarde, hora de Miami · masterclass completamente gratis · **sin cupo** · sin «3 y 4» (sí «3 horas a la semana» y «tres cosas»). Escuchar «bajar 30 libras» (Whisper oyó «bajarte entre libras»).
- 2026-12-11 · Voz limpia: mejorada en Adobe Enhance Speech (web), pendiente de descarga (Chrome bloqueó las descargas siguientes).
## Corte (cortador · 2026-12-11, modo sleep)
- **Secuencia:** `009_PARA-QUIEN-NO-ES_CORTES`, 1080×1920 a 25 fps, en el bin `01_REELS/009_PARA-QUIEN-NO-ES/02_SECUENCIAS`. Dura **55,32 s** (1383 fotogramas): 26 planos de 2,13 s de media (entre 1,08 y 3,20 s). Proyecto guardado y nada exportado.
- **Lista de cortes:** `04_PROYECTOS/PR/009_CORTES.json` y `plan_cortes.md`. Comprobada clip a clip en Premiere: los 26 planos cuadran en V1, A1 y A3.
- **Pistas:** V1 lleva el intermedio 2160 solo vídeo (subclip `009_VIDEO`). Los encuadres alternan **A = escala 50** y **B = escala 56 (≈112 %, cara a la altura y≈690)**. A3 lleva el original silenciado. V2 y A2 quedan libres.
- **A1 = voz PROVISIONAL** `009_VOZ_LIMPIA_TOMA-1_PROVISIONAL.wav` (reducción de ruido por ffmpeg, del Director). Va con los mismos in/out del corte y la ganancia recalculada por plano con esta voz (de −6,3 a −7,5 dB, pico a −4,5). ⚠ **Llega 25 ms tarde respecto a la toma** (medido en 3 puntos), así que cada clip de A1 entra 0,025 s después que el vídeo (en el JSON: `a1.desfase_compensado_s`). Cuando esté la voz de Adobe se cambia otra vez: hay que medir antes su desfase. El limitador sigue en la pista.
- **Cortes del 01 aplicados:**
  - fuera 0–39,1 (preparación y arranque en falso);
  - gancho 39,16; tramos 45,72–55,56, 55,92–64,92 (con la pausa de «y · volver» apretada) y 64,92–80,88;
  - las 3 cosas: 81,08–83,32 + 86,00–89,08 + 92,00–96,84.
- **Las dos «pausas» de 2,9 y 3,1 s no eran silencio:** había arranques en falso que la transcripción no recogió: «¿Cómo?» (83,72–84,04) y «y cómo aumentar tu…» (89,24–90,72). Lo comprobé transcribiendo esos tramos aparte. Quedan fuera.
- **Charla y CTA final:** fuera la charla («¿Salí en los perros?… ¿Dónde ponés?»). El CTA final entra en 102,64 para no arrastrar la cola de «ponés» y va hasta «…hora de Miami.» (109,48).
- **«30 libras» (46–52,6):** se corta tal cual; el 01 lo está revisando con la voz limpia y avisará si cambia algo.
- **Audio de exterior:** el ruido de fondo está en −25/−31 dB. Ganancia por frase con el pico a −4,5 dB (unos −6 dB sobre el original) y limitador a 0,97 en A1. Audio simulado: −16,6 LUFS.

- **v2 (2026-12-11, correcciones del editor):** dura **55,32 s** (sin cambios de corte; sin arranques en falso). Centrado: A escala 71 y B 79,5, con posición recalculada (la cara estaba a −154 px). ⚠ El plano queda mucho más cerrado. A1 sigue con la voz provisional. La v1 queda en Premiere como `…_CORTES_v1`. Ver `04_PROYECTOS/PR/cambios_v2.md`.

## B-roll
## Montaje y motion
## Correcciones del editor
## Export

## B-roll y gráficos (03 · B-ROLL, 2026-12-11)
- Plan v1: `03_RECURSOS/PLAN_GRAFICOS_BROLL.md`, con tiempos sobre la TOMA-1 y siguiendo la versión recomendada. Lleva 6 B-roll, 4 sólidos blancos, 2 negros, 4 acercamientos y 4 gráficos. El CTA es de anuncio, con el botón de registro.
- Películas de ClipCafe Pro: 01 Click (Pro solo la tiene en 1080p) y 02 Atrapado en el tiempo (4K).
- Falta: el clip IA de metabolismo, que hace el 06.

### 04 · MOTION · base v1 (2026-12-11)
- **Proyecto:** `04_PROYECTOS/AE/009_PARA-QUIEN-NO-ES_v1.aep`, comp `009_MAIN` 1080×1920 25 fps, 55,32 s. Scripts (repetibles) en `04_PROYECTOS/AE/scripts/`: base_009.jsx, subs_009.py/.json, diagramar_009.jsx, camara_009.jsx, legibilidad_009.jsx, voz_009.jsx.
- **Corte** desde 009_CORTES.json: 26 planos (A 50 % / B 56 %), sin fotogramas vacíos. **A1 = voz PROVISIONAL** (`03_RECURSOS/AUDIO/009_VOZ_LIMPIA_TOMA-1_PROVISIONAL.wav`) con `gan_db_a1` por plano.
- **Cambiar la voz cuando llegue la de Adobe (sin rehacer nada):** en AE, `$.global.VOZ_009 = "ruta/009_VOZ_LIMPIA_TOMA-1.wav"; $.global.VOZ_009_GAN = "gan_db"; $.evalFile(".../scripts/voz_009.jsx")` → reemplaza el metraje que usan todas las capas AUDIO · voz y repone la ganancia por plano. (O a mano: Archivo › Reemplazar metraje sobre el .wav provisional.)
- **Subtítulos GF:** 67 bloques (48 V1 · 19 V3) en Y 1060, partidos para 0,4–1,5 s. CTA «Haz clic en el enlace… y REGÍSTRATE», sin caja de comentario.
- **Legibilidad** (regla 056, toma clara: fondo blanco y camiseta blanca): altas luces −30, blancos −12 %, viñeta sutil; sombra del subtítulo 58 % + resplandor negro 28 %. Sin caja.
- **Cámara:** 15 empujes (40, 30 LIBRAS, NADA, 3 HORAS, EMPEZAR, GRATIS, TRUCO/SISTEMA, BASE, EMPRESA, PROCESOS, MISMA MANERA, TRES COSAS, FÁCIL, REGÍSTRATE, DOMINGO); curva webinar, vuelta en seco en el corte. Motion blur: al final.
- **Pendiente:** CTA con botón «Regístrate» / flecha y gráfico numerado de las «tres cosas» (con el plan del 03). Pistas superiores libres.
- **Frames:** `05_EXPORTS/CONTROL/009_v1_control_base_antes-legibilidad.png` y `009_v1_control_legibilidad.png`. **Sin export.**


### 04 · MOTION · plan del 03 montado (2026-12-11)
- **Subtítulos:** 67 bloques. «Esto no es para / TODOS» pasa a V3 para el SB1. «hora de Miami» entra entera.
- **Cámara:** `camara_009.jsx`, 45 claves.
- **Plan** (`plan_009.jsx`):
  - 6 B-roll: Click (el mando), Groundhog, oficina IA, torso IA, el escáner (sustituye a la IA02) y el torso.
  - 6 sólidos (TODOS, GRATIS, SISTEMA, FÁCIL, DOMINGO y «hora de Miami») y 3 flashes.
  - G1: lista glass de descartes con ✕ roja: «Bajar de peso rápido» (sin confirmar «30 libras» por el 01) y «3 horas a la semana». Se oculta durante Click.
  - G2: diagrama Base → Progreso → Ajuste, con glifos vectoriales en comps «GLIFO ·».
  - G3: «10 personas» con una fila de 10 personas que se tacha. El SUB 42 queda desactivado.
  - G4: diagrama de las tres cosas; el ③ entra sobre B06.
  - CTA: botón «REGÍSTRATE» ×2.
- Sin sólidos FALTA.
- **Director 2026-12-11:** el «30» no está confirmado, porque Whisper oye «bajarte entre libras». Cambios:
  - El subtítulo pasa a «el que quiere bajar libras» + «en un mes», sin cifra ni énfasis. Quedan 66 bloques y los números de bloque de plan_009 están corregidos.
  - La lista de descartes dice «Bajar de peso rápido».
  - Si el editor oye una cifra, se cambia en `subs_009.py`, línea 44.
- **EXPORT v1:** `05_EXPORTS/009_GABRIEL-FERNANDEZ_REEL_SEMANA-04_PARA-QUIEN-NO-ES_v1.mp4`.
  - 1383 frames, 55,32 s. Audio a −14,0 LUFS, pico −3,6 dBTP.
  - Frames: `05_EXPORTS/CONTROL/009_v1_EXPORT_frames.png`.

### 04 · MOTION · v2 (2026-12-11)
- **Proyecto:** `009_PARA-QUIEN-NO-ES_v2.aep`, guardado desde el v1 (que queda intacto). Montado desde `009_CORTES.json` v2 (55,32 s, 26 planos).
- **Centrado:** A al 71 % y B al 79,5 %, en los dos encuadres.
- **Voz:** provisional, con su ganancia `gan_db_a1` y −25 ms. Ese desfase ya lo aplica la base desde el JSON; no se vuelve a desplazar.
- **Orden del montaje:** legibilidad «toma», GFSubs, legibilidad «subs», diagramar, cámara y plan.
- **Descartes:** `GFW.descartes` en fichas glass, sin cuadro de texto.
  - «bajar libras en un mes» con báscula vectorial: entra a 6,89 y se tacha a 8,19. Desaparece durante el B01 y vuelve ya tachada (`ya: true`).
  - «+3 / horas a la semana»: entra a 13,95 y se tacha a 14,79.
  - ✕ roja animada con SFX de error y clic de entrada.
- **CTA:** `GFW.ctaClic` ×2, sin flecha. Clics a 24,95 («registrarte») y a 50,02 («REGÍSTRATE»).
- **B-roll v2 del 03:**
  - B01 Click desde 2.16 al 66 % (solo el plano 2.00–4.25);
  - B04 desde 4.16, en el corte de 36.44 (corrige los frames sueltos de los 35 s);
  - B05 desde 18.56, en el corte de 43.92;
  - B03 en el corte de 31.88;
  - B02 sale en 18.88 y B04 en 38.60, con el flash corrido a 18.88.
- **Uniones:** sin cambios de plano en ningún B-roll (umbral 0,12).
- **Música:** Stargazing (`musica_009.json`) a −21,8 dB, 36 claves.
- **Frames de control:** `05_EXPORTS/CONTROL/009_v2_AE_14frames.png`.
- **Export v2:** `05_EXPORTS/009_GABRIEL-FERNANDEZ_REEL_SEMANA-04_PARA-QUIEN-NO-ES_v2.mp4`. Los frames de control los aprobó el Director.
  - Render de 18 min 28 s, sin errores. Antes del limitador la mezcla daba −17,8 LUFS, con la música ≈19,8 dB por debajo.
  - Final: **−14,0 LUFS / −3,2 dBTP**, 55,32 s, 1383 frames.
  - Frames del export: `CONTROL/009_v2_EXPORT_8frames.png`. Intermedio borrado.

## v3 · Motion (04) · 2026-12-11 · montada salvo la música, esperando la canción y el visto bueno de frames
- Proyecto `009_PARA-QUIEN-NO-ES_v3.aep`, con `plan_009.jsx` y `roto_b04_009.jsx` (nuevo). Copia de la v2: `plan_009_v2.jsx`.
- Roto B04 (mate `ROTO/B04_cuerpo_96-156_mate.mov`):
  - SUB 45 a 800 y SUB 46 a 740/830, detrás de la figura;
  - la coronilla corta un 10–15 % de las letras y ninguna palabra queda tapada entera.
- B-roll v3 del 03:
  - B02: Edge of Tomorrow, al 50 %;
  - B05: Limitless.
- Cierre: bloques apilados (`GFW.checklistBloques`).
- Zona segura: descartes, «10 personas», diagrama en fila y CTA ×2 sobre 1500.
- «Progreso» en ámbar.
- B06 alargado hasta 48.24 (regla de ≥8 frames).
- Música: sigue la de la v2 hasta que el Director confirme la canción.

## v4 · Motion (04) · 2026-12-11 · exportada
- Proyecto `009_PARA-QUIEN-NO-ES_v4.aep`. La v3 no se exportó.
- **Oscurecimiento:** grado «legibilidad toma» de la v1 APAGADO en 26 capas.
  - Prueba a 1,34 s frente al bruto 40,5 s: After +1,1 % y export −0,7 % frente a After. Antes era −36 %.
  - Proyecto a 16 bpc, MP4 bt709.
- **Sólidos:** restaurados y ajustados al encaje; 6/6 dentro.
- **Roto B04 y cierre en bloques:** aprobados.
- **Música:** Stargazing a −16 dB; voz −17,8 LUFS; margen mediano 14 dB, mínimo 13,6 dB.
- **Export:** `009_…_v4.mp4`, −14,0 LUFS / −3,0 dBTP, 1383 frames, bt709. Frames en `CONTROL/009_v4_EXPORT_8frames.png`.
