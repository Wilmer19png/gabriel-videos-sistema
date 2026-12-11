# 028 · DE-XL-A-M

- Tipo: CAMARA (formato webinar: Gabriel en estudio oscuro con taza; sólidos, bloques, flash, CTA a masterclass)
- Semana: por confirmar
- Material: `02_PRODUCCION/028_CAMARA_DE-XL-A-M/01_BRUTOS/` — 1 toma, estudio oscuro (8K vertical 4320×7680, 25 fps, HEVC; intermedio 2160×3840 ProRes LT en `01_BRUTOS/2160/`)
- Duración bruta: 2:20
- Estado: ingesta ☑ · transcripción ☑ · corte ☐ · b-roll ☐ · montaje ☐ · revisión ☐ · export ☐
- Referencias del formato: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/` + artefacto «Formato webinar: catálogo de lo nuevo» (https://claude.ai/artifact/GVVBGcStY3pAF5k2M5z3qo)
- Reglas del formato: curva de cámara arranque rápido + cola larga (CORRECCIONES 2026-12-11); comp y export a 1080×1920.

## Transcripción
- Archivos: `02_PRODUCCION/028_CAMARA_DE-XL-A-M/02_TRANSCRIPCION/TOMA-1/` (txt, json, SRT, texto_subtitulos, mapa_calor) + `02_TRANSCRIPCION/notas_transcripcion.md`. Transcrito del WAV original.
- Caso Edgar (más de 50 libras, de talla XL a M) → lo que te venden afuera (rutina de ChatGPT, dieta en un documento, grupito de WhatsApp, reto de 21 días) → su equipo en el programa → garantía de devolución → «me siento increíble», 10 km → CTA. Versión recomendada ≈ 80 s de voz.
- Cortes: quitar 0:00–0:21 (sin habla), la lista v1 con el taco (0:29–0:46), «un reto de 22 días» (0:55,7) y la garantía v1 (1:22,6–1:33,8; usar la v2 desde 1:36,35).
- CTA: comentar **TESTO** (2:16,0) · **domingo, 6 de la tarde, hora de Miami** · **masterclass completamente gratis** · **primeras 200 personas** · enlace por DM · sin «3 y 4». Pendiente de que el Director confirme que la garantía y el cupo están aprobados (ADN §10).
- 2026-12-11 · Voz limpia lista (TOMA-1): `03_RECURSOS/AUDIO/028_VOZ_LIMPIA_TOMA-1.wav` — Adobe Enhance Speech web (v2, valores por defecto: voz 50 %, música 10 %, fondo 10 %; subida en MP3 320k, bajada en MP3 y pasada a WAV 48 kHz estéreo 24 bit). Sincronía con el original: 0 muestras; duración idéntica (139,68 s). Silencios −44,9 → −64,2 dBFS; nivel medio −19 dBFS (subir ganancia en Premiere).
## Corte (cortador · 2026-12-11, modo sleep)
- **Secuencia:** `028_DE-XL-A-M_CORTES`, 1080×1920 a 25 fps, en el bin `01_REELS/028_DE-XL-A-M/02_SECUENCIAS`. Dura **74,12 s** (1853 fotogramas): 36 planos de 2,06 s de media (entre 0,88 y 3,36 s). Proyecto guardado y nada exportado.
- **Lista de cortes:** `04_PROYECTOS/PR/028_CORTES.json` y `plan_cortes.md`. Comprobada clip a clip en Premiere: los 36 planos cuadran en V1, A1 y A3.
- **Pistas:** V1 lleva el intermedio 2160 solo vídeo (subclip `028_VIDEO`). Los encuadres alternan **A = escala 50** y **B = escala 56 (≈112 %, posición y 997 para mantener la cara)**. A1 lleva `028_VOZ_LIMPIA_TOMA-1.wav` (0,0 ms de desfase), con limitador a 0,97 (−3 dB). A3 lleva el original silenciado. V2 y A2 quedan libres.
- **Cortes del 01 aplicados:**
  - fuera 0–21,4 (sonido sin habla) y la lista v1 de 28,75 a 48,2 (arranques en falso y el «fuck»);
  - fuera «un reto de 22 días» (55,6–57,35), así que «…WhatsApp,» se une con «un reto de 21 días»;
  - fuera la garantía v1 (82,5–96,28), así que «…por tu ejecución,» se une con «Y por eso, si tú no ves resultados…» (v2);
  - se aprieta la pausa tras «porque» (100,6 → 101,56);
  - el resto de silencios de más de 0,25 s se cortan en el valle de energía.
- **Bordes:** con los tiempos del JSON y la energía, todos caen en silencio. «DM.» acaba en 138,06.
- **Para el Director, ADN:** queda la v2 de la garantía, «te devolvemos tu dinero» (la v1 decía «no pagas nada»), y el cupo «para las primeras 200 personas» (117,8–120,8). El audio se deja tal cual. Falta confirmar que las dos frases están aprobadas antes de rotularlas.
- **Volumen:** ganancia por frase con el pico a −4,5 dB. Audio simulado: −18,3 LUFS. El −14 LUFS final se hace en After.

- **v2 (2026-12-11):** revisado con Whisper sobre el v1: sin arranques en falso y centrado (−15 px). Sin cambios: **74,12 s**. Ver `04_PROYECTOS/PR/cambios_v2.md`.

## B-roll
## Montaje y motion
## Correcciones del editor
## Export

## B-roll y gráficos (03 · B-ROLL, 2026-12-11)
- Plan v1: `03_RECURSOS/PLAN_GRAFICOS_BROLL.md`, con tiempos sobre la TOMA-1 y siguiendo la versión recomendada. Lleva 9 B-roll, 4 sólidos blancos, 2 negros, 5 flashes, 4 acercamientos, 6 gráficos (rejilla de Edgar, +50 libras, 200 personas) y el CTA con TESTO.
- Películas bajadas de ClipCafe Pro en 4K: 01 Náufrago, 03 Atrapado en el tiempo y 07 Forrest Gump.
- Falta: el clip de metabolismo de IA, que hace el 06 (el mismo que IA02 del 027).

### 04 · MOTION · base v1 (2026-12-11)
- **Proyecto:** `04_PROYECTOS/AE/028_DE-XL-A-M_v1.aep`, comp `028_MAIN` 1080×1920, 25 fps, 74,12 s. Scripts en `04_PROYECTOS/AE/scripts/`: base_028.jsx, subs_028.py y su .json, diagramar_028.jsx, camara_028.jsx. Son los mismos del 027 y se pueden repetir.
- **Corte:** sale de 028_CORTES.json. V1 lleva los 36 planos, A al 50 % y B al 56 % con y 997. A1 lleva la voz limpia con la ganancia de cada plano. No queda ningún fotograma vacío.
- **Subtítulos GF:** 82 bloques (60 V1 y 22 V3) en Y 1060, con los tiempos de la TOMA-1 recolocados según los cortes. Las líneas largas van partidas.
  - «te devolvemos tu dinero» y «para las primeras / 200 personas» van **tal cual, en subtítulo normal**, sin sólido, sin gráfico y sin acercamiento: el editor aún tiene que aprobarlas.
- **Cámara:** 16 empujes con la curva webinar (106–110 %) en las frases clave y vuelta en seco en el corte. Motion blur todavía no: va al final.
- **Pistas de arriba libres** para el plan de B-roll y gráficos del 03.
- **Frame de control:** `05_EXPORTS/CONTROL/028_v1_control_base.png`. **No se ha exportado.**

### 04 · MOTION · plan del 03 montado + EXPORT v1 (2026-12-11)
- **Subtítulos rehechos** (82 bloques). «a dar esta garantía» queda como subtítulo normal: sin palabra grande, sin empuje de cámara ni flash.
- **Cámara:** `camara_028.jsx` relanzado, 45 claves en 29 tramos.
- **Plan** (`plan_028.jsx`, montado con la columna «Secuencia»):
  - 9 B-roll: Cast Away, Groundhog, Forrest y la pantalla del escáner, que sustituye a la IA02.
  - 4 sólidos: SOLO, DOMINGO, «hora de Miami» (entera, sin retraso entre palabras) y FÁCIL.
  - 3 flashes.
  - G1: rejilla de fotos de Edgar.
  - G2: fila de 4 fichas glass con glifos vectoriales (IA, documento, chat y calendario «21»).
  - G3 y G6: diagramas al 130 % (dy 260). En G3 la etiqueta 1 dice solo «Experto», para que no choque con la línea.
  - G4: «+50 libras» y «XL → M», con la flecha dibujada en vector porque la Helvetica no trae «→».
  - CTA de comentario «TESTO».
  - No hay gráfico de «200 personas». La fila 19 (testimonio de Edgar) no se pone porque no está transcrita.
- **Export:** `05_EXPORTS/028_GABRIEL-FERNANDEZ_REEL_SEMANA-04_DE-XL-A-M_v1.mp4`.
  - 1080×1920, 25 fps, 74,12 s. Audio a **−14,0 LUFS** con pico **−3,1 dBTP**.
  - El primer aerender falló en el frame 1517 con el error 14 del exportador H.264: dejó negro el resto. El segundo pase salió limpio, con los 1853 frames.
- **Frames del export:** `05_EXPORTS/CONTROL/028_v1_EXPORT_frames.png`.
- **Re-export (mismo nombre v1):** en el primer export, «hora de Miami» mostraba «hora» suelto unos 0,2 s, porque cada palabra tenía su propio marcador.
  - En el .aep quedó un solo marcador. En `subs_028.py` las tres palabras llevan la misma marca.
  - Re-render limpio: 1853 frames, −14,0 LUFS, pico −3,1 dBTP.
  - El mismo arreglo va en `subs_008.py` (los dos «hora de Miami») y en `subs_009.py`.

### 04 · MOTION · v2 (2026-12-11)
- **Proyecto:** `028_DE-XL-A-M_v2.aep`, guardado desde el v1 (que queda intacto). El corte no cambia, así que solo se rehizo `plan_028.jsx` (copia del v1: `plan_028_v1.jsx`).
- **Tramos v2 del 03:** B06 desde 7.87 al 97 % (plano 7.71–10.79) y B08 desde 18.54 al 85 % (plano 18.38–21.08).
- **Uniones:** el B05 pasa de 27.93 a 27.88 y el B07 de 49.52 a 49.44, los dos a la entrada en el corte de Gabriel. La cifra «+50 / XL → M» termina en 49.44. Sin cambios de plano en ningún B-roll (umbral 0,12).
- **Música:** SLAY! (`musica_028.json`) a −32,1 dB, 51 claves, fade in 0,2 s y fade out 1,2 s.
- **Sólidos:** el texto se acerca de 100 a 108 % y luego deriva.
- **Frames de control:** `05_EXPORTS/CONTROL/028_v2_AE_14frames.png`.
- **Export v2:** `05_EXPORTS/028_GABRIEL-FERNANDEZ_REEL_SEMANA-04_DE-XL-A-M_v2.mp4`.
  - Render de 7 min 54 s, sin errores. Antes del limitador la mezcla daba −18,3 LUFS.
  - Final: **−14,0 LUFS / −2,8 dBTP**, 74,12 s, 1853 frames.
  - Frames del export: `CONTROL/028_v2_EXPORT_8frames.png`. Intermedio borrado.

## v3 · Motion (04) · 2026-12-11 · montada, esperando el visto bueno de frames para exportar
- Proyecto `04_PROYECTOS/AE/028_DE-XL-A-M_v3.aep`, rehecho con `plan_028.jsx`. Copia de la v2: `plan_028_v2.jsx`.
- Zona segura, nada bajo Y 1500 (comprobado con `04_PLANTILLAS/AE/scripts/zona_segura.jsx`):
  - rejilla de Edgar más pequeña;
  - subtítulos de la rejilla a 1183/1300;
  - fila G2 a 1360;
  - diagrama del equipo en fila a 1275;
  - «+50 / XL → M» subido.
- Icono de WhatsApp vectorial (`GFW.iconoVector`). Cada icono entra con su palabra:
  - fila: ChatGPT 10.03, DOCUMENTO 11.61, WHATSAPP 12.95, 21 DÍAS 14.01;
  - equipo: experto 24.55, consultoría 28.47, médico 30.45.
- Cierre: barra de pasos en ámbar (`GFW.checklistBarra`), en lugar del diagrama en V.
- B-roll v3 del 03:
  - B03: Truman Show, al 110 % y subido para no tapar la cara;
  - B09: retrato sin camiseta, hasta 68.72.
- Planos de menos de 8 frames: 0 (`planos_cortos.jsx`). Uniones limpias. Música SLAY! a −27.1 dB (regla de 14/12 dB).

## 2026-12-11 · v3 aprobada y publicada por el editor: no se toca
- La v4 se descartó (`028_DE-XL-A-M_v4_descartado.aep`). No hay ningún mp4 v4.
- **Comprobado:** los subtítulos de los sólidos de la v3 están limpios (las mismas escalas que en la v2) y `solidos_encaje.jsx` da 4/4 sólidos dentro. El fallo de escala acumulada no llegó a la v3 publicada.
