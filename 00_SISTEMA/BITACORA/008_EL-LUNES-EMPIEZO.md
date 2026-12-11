# 008 · EL-LUNES-EMPIEZO

- Tipo: CAMARA (formato webinar: Gabriel en estudio oscuro con taza; sólidos, bloques, flash, CTA a masterclass); es un AD (anuncio): CTA por confirmar
- Semana: por confirmar
- Material: `02_PRODUCCION/008_CAMARA_EL-LUNES-EMPIEZO/01_BRUTOS/` — 1 toma (AD), exterior con camiseta blanca (8K vertical 4320×7680, 25 fps, HEVC; intermedio 2160×3840 ProRes LT en `01_BRUTOS/2160/`)
- Duración bruta: 2:40
- Estado: ingesta ☑ · transcripción ☑ · corte ☐ · b-roll ☐ · montaje ☐ · revisión ☐ · export ☐
- Referencias del formato: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/` + artefacto «Formato webinar: catálogo de lo nuevo» (https://claude.ai/artifact/GVVBGcStY3pAF5k2M5z3qo)
- Reglas del formato: curva de cámara arranque rápido + cola larga (CORRECCIONES 2026-12-11); comp y export a 1080×1920.

## Transcripción
- Archivos: `02_PRODUCCION/008_CAMARA_EL-LUNES-EMPIEZO/02_TRANSCRIPCION/TOMA-1/` (txt, json, SRT, texto_subtitulos, mapa_calor) + `02_TRANSCRIPCION/notas_transcripcion.md`. Transcrito del WAV original.
- AD: para empresarios de más de 40 que llevan años diciendo que el lunes empiezan → el problema es empezar en el orden equivocado → poco, bien hecho, adherencia → masterclass (3 cosas) → «haz clic en el enlace y regístrate ahora». Versión recomendada ≈ 66 s.
- Cortes: quitar la preparación (0:00–0:29,9), los arranques de la masterclass (0:45–0:49), «No lo quites» y la v1 del desarrollo con el taco (1:07–1:44). Usar la v2 (1:44,19–2:02,88). Para la masterclass, juntar «Este domingo a las 6 de la tarde, hora de Miami,» (0:53,29–0:54,90) con «estoy haciendo…» (1:00,51–1:05,97).
- CTA: **sin palabra para comentar** (clic en el enlace) · domingo, 6 de la tarde, hora de Miami · masterclass completamente gratis · **sin cupo** · sin «3 y 4» (sí «tres cosas fundamentales», número uno, dos y tres).
- 2026-12-11 · Voz limpia: mejorada en Adobe Enhance Speech (web), pendiente de descarga (Chrome bloqueó las descargas siguientes).
## Corte (cortador · 2026-12-11, modo sleep)
- **Secuencia:** `008_EL-LUNES-EMPIEZO_CORTES`, 1080×1920 a 25 fps, en el bin `01_REELS/008_EL-LUNES-EMPIEZO/02_SECUENCIAS`. Dura **66,96 s** (1674 fotogramas): 36 planos de 1,86 s de media (entre 0,92 y 3,16 s). Proyecto guardado y nada exportado.
- **Lista de cortes:** `04_PROYECTOS/PR/008_CORTES.json` y `plan_cortes.md`. Comprobada clip a clip en Premiere: los 36 planos cuadran en V1, A1 y A3.
- **Pistas:** V1 lleva el intermedio 2160 solo vídeo (subclip `008_VIDEO`). Los encuadres alternan **A = escala 50** y **B = escala 56 (≈112 %, cara a la altura y≈680)**. A3 lleva el original silenciado. V2 y A2 quedan libres.
- **A1 = voz PROVISIONAL** `008_VOZ_LIMPIA_TOMA-1_PROVISIONAL.wav` (reducción de ruido por ffmpeg, del Director). Va con los mismos in/out del corte y la ganancia recalculada por plano con esta voz (de −6,3 a −7,5 dB, pico a −4,5). ⚠ **Llega 25 ms tarde respecto a la toma** (medido en 3 puntos), así que cada clip de A1 entra 0,025 s después que el vídeo (en el JSON: `a1.desfase_compensado_s`). Cuando esté la voz de Adobe se cambia otra vez: hay que medir antes su desfase. El limitador sigue en la pista.
- **Cortes del 01 aplicados:**
  - gancho 29,84–34,16 y el dolor 35,72–44,60;
  - «Este domingo a las 6 de la tarde, hora de Miami,» (53,20–54,96) unido a «estoy haciendo una masterclass…» de la v4 (desde 60,52). Whisper estiraba «para» por la pausa (62,61–64,11): se partió a mano y se quitó la pausa (63,22–63,98);
  - fuera la charla, la v1 del desarrollo y los arranques en falso con el taco (66,3–104,1);
  - desarrollo v2 104,12–123,16, solución 123,44–136,36, CTA desde «en la masterclass…» (137,68), sin «En la clase,»;
  - quitada la «y» suelta de 140,52: el plano acaba en «Miami,» (140,52) y el siguiente entra en «te voy a enseñar» (140,56);
  - cierre «Así que haz clic en el enlace y regístrate ahora.» hasta 157,36.
- **Audio de exterior:** los silencios están entre −28 y −33 dB, así que los cortes van en los valles de ese nivel. Ganancia por frase con el pico a −4,5 dB (el original es fuerte, se baja unos −6 dB) y limitador a 0,97 en A1. Audio simulado: −16,4 LUFS.
- **Pantalla:** el CTA empieza en «en la masterclass…»; en el subtítulo, «En» con mayúscula. Es anuncio: no hay palabra para comentar.

## B-roll
## Montaje y motion
## Correcciones del editor
## Export

## B-roll y gráficos (03 · B-ROLL, 2026-12-11)
- Plan v1: `03_RECURSOS/PLAN_GRAFICOS_BROLL.md`, con tiempos sobre la TOMA-1 y siguiendo la versión recomendada. Lleva 10 B-roll, 5 sólidos blancos, 3 negros, 5 acercamientos y 5 gráficos. El CTA es de anuncio, sin caja de comentario.
- Películas bajadas de ClipCafe Pro en 4K: 02 El gran Gatsby, 03 Atrapado en el tiempo y 07 El lobo de Wall Street.
- Falta: el clip IA de metabolismo, que hace el 06.

### 04 · MOTION · base v1 (2026-12-11)
- **Proyecto:** `04_PROYECTOS/AE/008_EL-LUNES-EMPIEZO_v1.aep`, comp `008_MAIN` 1080×1920 25 fps, 66,96 s. Scripts (repetibles) en `04_PROYECTOS/AE/scripts/`: base_008.jsx, subs_008.py/.json, diagramar_008.jsx, camara_008.jsx, legibilidad_008.jsx, voz_008.jsx.
- **Corte** desde 008_CORTES.json: 36 planos (A 50 % / B 56 %), sin fotogramas vacíos. **A1 = voz PROVISIONAL** (`03_RECURSOS/AUDIO/008_VOZ_LIMPIA_TOMA-1_PROVISIONAL.wav`) con `gan_db_a1` por plano.
- **Cambiar la voz cuando llegue la de Adobe (sin rehacer nada):** en AE, `$.global.VOZ_008 = "ruta/008_VOZ_LIMPIA_TOMA-1.wav"; $.global.VOZ_008_GAN = "gan_db"; $.evalFile(".../scripts/voz_008.jsx")` → reemplaza el metraje que usan todas las capas AUDIO · voz y repone la ganancia por plano. (O a mano: Archivo › Reemplazar metraje sobre el .wav provisional.)
- **Subtítulos GF:** 71 bloques (51 V1 · 20 V3) en Y 1060, partidos para 0,4–1,5 s. CTA «En la masterclass» con «En» en mayúscula; cierre «y REGÍSTRATE AHORA».
- **Legibilidad** (regla 056, toma clara: fondo blanco y camiseta blanca): altas luces −30, blancos −12 %, viñeta sutil; sombra del subtítulo 58 % + resplandor negro 28 %. Sin caja.
- **Cámara:** 18 empujes (40, EMPIEZAN, SÍ, TRES SEMANAS, EMPEZAR, DOMINGO, GRATIS, ORDEN EQUIVOCADO, MOTIVACIÓN, PRECIO, FUERZA, MÚSCULO, AL REVÉS, ADHERENCIA, INTENSIDAD, FUNDAMENTALES, FÁCIL, REGÍSTRATE AHORA); curva webinar, vuelta en seco en el corte. Motion blur: al final.
- **Pendiente:** CTA con botón «Regístrate» / flecha y gráfico numerado de las «tres cosas» (con el plan del 03). Pistas superiores libres.
- **Frames:** `05_EXPORTS/CONTROL/008_v1_control_base_antes-legibilidad.png` y `008_v1_control_legibilidad.png`. **Sin export.**


### 04 · MOTION · plan del 03 montado (2026-12-11)
- **Voz:** las 36 capas `AUDIO · voz` del .aep se adelantan 25 ms. El comentario de la comp lleva la marca «desfase25» para que no se aplique dos veces.
- **Subtítulos:** 70 bloques, sin bloques débiles de una sola palabra. «hora de Miami» entra entera: un solo marcador y retraso 0.
- **Cámara:** `camara_008.jsx` relanzado, 55 claves.
- **Plan** (`plan_008.jsx`):
  - 10 B-roll: Gatsby, Groundhog, El lobo de Wall Street (encuadre en McConaughey), Gabriel con peso muerto y en la costa, IA, y el escáner en B09.
  - 8 sólidos (5 blancos y 3 negros) y 4 flashes.
  - G1: fila de 4 iconos (tarjeta, «3 semanas», avión y barras).
  - G2: fila de 3 iconos (mancuerna, plato y reloj).
  - G3: curva de MÚSCULO que baja con la edad.
  - G4: lista con 4 checks.
  - Rótulo glass «DOMINGO · 6 PM · HORA DE MIAMI».
  - G5: diagrama de las tres cosas al 130 %.
  - CTA: botón «REGÍSTRATE» con flecha que rebota.
- Sin sólidos FALTA.
- **EXPORT v1:** `05_EXPORTS/008_GABRIEL-FERNANDEZ_REEL_SEMANA-04_EL-LUNES-EMPIEZO_v1.mp4`.
  - 1674 frames, 66,96 s. Audio a −14,0 LUFS, pico −3,3 dBTP.
  - Frames: `05_EXPORTS/CONTROL/008_v1_EXPORT_frames.png`.
- **Director 2026-12-11:** fuera los sólidos negros de «un poco más» (13) y «también tiene un» (31). Un negro solo lleva un dato clave, como «hora de Miami». Los subtítulos vuelven al plano de Gabriel.
  - Se re-exporta con el mismo nombre v1.
  - El intermedio anterior queda como `_render_AE_008_v1_sin_limitador_ANTERIOR.mp4`.
