# 027 · CASO-NELSON

- Tipo: CAMARA (formato webinar: Gabriel en estudio oscuro con taza; sólidos, bloques, flash, CTA a masterclass)
- Semana: por confirmar
- Material: `02_PRODUCCION/027_CAMARA_CASO-NELSON/01_BRUTOS/` — 2 tomas: TOMA-1_PREVIA (0:24) + TOMA-2 (2:30) (8K vertical 4320×7680, 25 fps, HEVC; intermedio 2160×3840 ProRes LT en `01_BRUTOS/2160/`)
- Duración bruta: 2:54 en total
- Estado: ingesta ☑ · transcripción ☑ · corte ☐ · b-roll ☐ · montaje ☐ · revisión ☐ · export ☐
- Referencias del formato: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/` + artefacto «Formato webinar: catálogo de lo nuevo» (https://claude.ai/artifact/GVVBGcStY3pAF5k2M5z3qo)
- Reglas del formato: curva de cámara arranque rápido + cola larga (CORRECCIONES 2026-12-11); comp y export a 1080×1920.

## Transcripción
- 2026-12-11 · Voz limpia lista (TOMA-2): `03_RECURSOS/AUDIO/027_VOZ_LIMPIA_TOMA-2.wav` — Adobe Enhance Speech web (v2, valores por defecto: voz 50 %, música 10 %, fondo 10 %; subida en MP3 320k, bajada en MP3 y pasada a WAV 48 kHz estéreo 24 bit). Sincronía con el original: 0 muestras; duración idéntica (150,24 s). Silencios −45,7 → −70,3 dBFS; nivel medio −20 dBFS (subir ganancia en Premiere). TOMA-1_PREVIA: mejorada en Adobe, falta descargarla.
- Archivos: `02_PRODUCCION/027_CAMARA_CASO-NELSON/02_TRANSCRIPCION/TOMA-2/` (txt, json, SRT, texto_subtitulos, mapa_calor) + `02_TRANSCRIPCION/notas_transcripcion.md`. Transcrito del WAV original. TOMA-1_PREVIA descartada (solo charla).
- Caso Nelson (cirujano ocupado, testosterona bien, no era disciplina) → «más no es mejor, mejor estructurado sí es mejor» → plan para su agenda → **testimonio de Nelson 5–8 s** (`03_RECURSOS_GABRIEL/06_TESTIMONIOS/TOP_NELSON-LEON/`) → «Si tu metabolismo no está listo…» → CTA. Útil ≈ 61 s + testimonio.
- Cortes clave: usar «Su testosterona estaba bien» v1 + «entonces…», y «Piensa en esto» v2 (0:29,96). Quitar «esta se» + 18,7 s de silencio (0:53–1:12) y la charla de producción (1:16–1:57).
- CTA: comentar **TESTO** (2:26,1) · **domingo, 6 de la tarde, hora de Miami** · **masterclass completamente gratis** · enlace por DM · **sin cupo** · sin «3 y 4».
## Corte (cortador · 2026-12-11, modo sleep)
- **Secuencia:** `027_CASO-NELSON_CORTES`, 1080×1920 a 25 fps, en el bin `01_REELS/027_CASO-NELSON/02_SECUENCIAS`. Dura **64,72 s** (1618 fotogramas): 31 planos de Gabriel (1,89 s de media; entre 0,88 y 3,36 s) más el testimonio. Proyecto guardado y nada exportado.
- **Lista de cortes:** `04_PROYECTOS/PR/027_CORTES.json` (in/out de la fuente en fotogramas y segundos, posición en la secuencia, encuadre, escala, ganancia y texto) y `plan_cortes.md`. Si Premiere falla, el 04 puede montarlo en After desde ahí.
- **Pistas:** V1 lleva el intermedio `01_BRUTOS/2160/…TOMA-2_2160.mov`, solo vídeo (subclip `027_VIDEO`). Los encuadres alternan **A = escala 50 (100 %)** y **B = escala 56 (≈112 %, posición y 1008 para mantener la cara)**. A1 lleva `027_VOZ_LIMPIA_TOMA-2.wav` (0,0 ms de desfase con la toma) y A3 el audio original silenciado (subclip `027_AUDIO_ORIGINAL`). V2 y A2 llevan el testimonio.
- **Decisiones del 01 y del Director aplicadas:**
  - Testosterona v1 (15,12–16,16) + «entonces…» (18,04).
  - «Piensa en esto» v2 (29,96–35,62).
  - Fuera «esta se» y el silencio (52,3–71,9) y toda la charla de producción (76,1–119,05).
  - El resto de silencios de más de 0,25 s se cortan en el valle de energía.
- **Bordes corregidos con los tiempos del JSON y la energía** (las notas y el mapa de calor estaban desplazados):
  - «presión.» acaba en 52,15, no en 51,82;
  - «dijo:» acaba en 76,10, no en 75,95;
  - «eso?» acaba en 120,16, no en 119,86.
  - En esas zonas el mapa de calor va hasta 0,2 s desplazado: se usó `transcripcion.json`.
- **Testimonio de Nelson** (0:34:18–0:40:19, fotogramas 868–1019): `Nelson Leon.mp4` de 27,583 a 33,623 s, «No tenemos ni 10 semanas y ya hay un cambio tanto en crecimiento, volumen, definición, talla, peso.». Remata «esto fue lo que nos dijo:» con el resultado concreto.
  - Va a pantalla completa (vertical, escala 100), con A2 a −0,5 dB (pico −4,5), marcador cian y etiqueta verde.
  - ⚠ **El vídeo trae subtítulos quemados abajo**: el 04 tiene que taparlos o poner los suyos encima.
- **Volumen:** ganancia por frase con el pico a −4,5 dB y limitador forzado a 0,97 (−3 dB) en A1. Audio del corte simulado: −18,5 LUFS. El −14 LUFS final se hace en After.

- **v2 (2026-12-11, correcciones del editor):** dura **62,12 s** (antes 64,72). Fuera el arranque en falso «y qué es lo que tiene que hacer» (138,56–139,56) y fuera «Entonces, ¿por qué digo eso?» (119,10–120,02). El centrado no hace falta (−28 px). El testimonio sigue igual. La v1 queda en Premiere como `027_CASO-NELSON_CORTES_v1`. Detalle en `04_PROYECTOS/PR/cambios_v2.md`.

## B-roll
## Montaje y motion
### 04 · MOTION · base v1 (2026-12-11)
- **Proyecto:** `04_PROYECTOS/AE/027_CASO-NELSON_v1.aep`, comp `027_MAIN` 1080×1920, 25 fps, 64,72 s. Scripts en `04_PROYECTOS/AE/scripts/`: base_027.jsx, subs_027.py y su .json, diagramar_027.jsx, testimonio_027.jsx, camara_027.jsx. Todos se pueden repetir.
- **Corte:** sale de `PR/027_CORTES.json`, la misma lista que la secuencia de Premiere.
  - V1 son los 31 planos «A · TOMA-2 · NN A/B»: el A al 50 % y el B al 56 % con y 1008. Van sin su audio.
  - A1 es la voz limpia («AUDIO · voz · NN»), con la ganancia de cada plano.
  - No queda ningún fotograma sin imagen.
- **Subtítulos GF:** 68 bloques (50 V1 y 18 V3) en la línea Y 1060, sobre el pecho.
  - Los tiempos son los de `transcripcion.json`, recolocados según los cortes.
  - El testimonio se transcribió aparte (`02_TRANSCRIPCION/TESTIMONIO_NELSON/`).
  - Las frases largas se partieron en dos. Dos bloques pasan un poco de 1,5 s: «definición talla peso» (1,54) y «a las 6 de la tarde / hora de Miami» (1,66).
- **Testimonio** (34,72–40,76):
  - El clip va al 110 %, para que la barra negra de abajo quede fuera del cuadro.
  - Sus subtítulos quemados (y 1476–1526) los tapa una franja a todo el ancho, de y 1418 a 1584: capa de ajuste con desenfoque de cuadro 45 y sólido negro al 70 %, con calado.
  - Nuestros subtítulos GF van centrados dentro de la franja. Los suyos no se leen.
- **Cámara:** null «CAM · control» en Z con la cámara emparentada; Z0 −1600.
  - Hay 12 empujes con la curva webinar (arranque rápido y cola larga), de 106 a 110 %. Caen en CIRUJANO, SEGUÍA IGUAL, PRESIÓN, DISCIPLINA, RESULTADOS, MÁS NO ES MEJOR, SÍ ES MEJOR, 4 semanas, NO LA USA, DOMINGO, GRATIS y TESTO.
  - En el corte siguiente vuelve a 100 % en seco, y el salto entre el encuadre A y el B lo tapa.
  - Solo Gabriel va en 3D. Motion blur todavía no: va al final.
- **Huecos:** las pistas de arriba siguen libres para el B-roll, los sólidos, los flashes, los gráficos y el CTA del plan del 03 (`03_RECURSOS/PLAN_GRAFICOS_BROLL.md`), que se montan cuando el Director lo pase.
- **Frames de control:** `05_EXPORTS/CONTROL/027_v1_control_general.png` y `027_v1_control_testimonio.png`. **No se ha exportado**: espera la revisión del Director.
### 04 · MOTION · plan del 03 montado, v2 (2026-12-11)
- **Base v1 aprobada por el Director.** Los dos bloques largos van partidos: «definición / talla peso» y «a las 6 de la tarde» / «hora de Miami». El segundo va en SN2. Hay 70 bloques.
- **Script `plan_027.jsx`** (repetible). Los tiempos del plan del 03 se pasaron de la TOMA-2 a la secuencia con 027_CORTES.json y se ajustaron a los cortes y a los bloques.
  - **B-roll a pantalla completa** (2D, sin audio): B01 Strange 1,00–1,80 · B02 curl 1,80–3,16 · **FALTA IA01 espejo** 3,16–5,36 (sólido gris con marcador) · B04 presión 6,00–8,60 · B05 laboratorio 8,60–9,88 · B06 caminadora 13,64–15,36 · B07 parrilla 15,36–16,64 · B08 Forrest 24,00–25,52 · **FALTA IA02 metabolismo** 42,04–44,48 · B10 torso 58,12–59,96.
    - Las películas traen bandas 2.39:1 quemadas: van escaladas para que no se vean. Forrest está desplazado a la derecha.
  - **B05 y G1 movidos:** el plan los ponía sobre la segunda «testosterona estaba bien», que está fuera del corte. Van sobre la primera (8,60–9,88).
  - **Sólidos:**
    - Blancos con Bloques: SB1 DISCIPLINA 11,68 · SB2 MÁS NO ES MEJOR 18,68 · SB3 NO LA USA 44,48 · SB4 DOMINGO 46,36 · SB5 FÁCIL 59,96.
    - Negros con Flash: SN1 RESULTADOS 16,64 · SN2 hora de Miami 48,12.
  - **Flashes** en 5,36, 9,88 y 25,52.
  - **Gráficos** (iconos de la casa, sin descargas):
    - G1: tarjeta glass «Testosterona ✓ NORMAL».
    - G2: zapatilla y plato tachados con ✕ roja animada.
    - G3: diagrama Su vida → Agenda → Presión (27,7–30,5).
    - G5: diagrama Testosterona → Metabolismo → Grasa y músculo (52,9–58,1).
    - G4: rejilla 2×2 de Nelson (31,48–34,72) con «NELSON» grande. Los tres subtítulos de ese tramo bajan a Y 1520.
  - **CTA:** caja de comentario a Y 1380; escribe TESTO desde 62,92 y sale la flecha azul. Sin la cifra 200.
- **Cámara v2:** Z1 Nelson, Z2 Piénsalo, Z3 ¿Sabes por qué? (112 %), Z4 ¿por qué digo eso?, Z5 GRATIS, más SÍ ES MEJOR y TESTO. Los empujes que quedaban tapados se quitaron.
- **Motion blur** activado al final (comp más capas animadas, obturador de 180°).
- **Frames de control:** `05_EXPORTS/CONTROL/027_v2_control_plan.png` y `027_v2_control_forrest.png`. **No se ha exportado.**

## Correcciones del editor
## Export

## B-roll y gráficos (03 · B-ROLL, 2026-12-11)
- Plan v1: `03_RECURSOS/PLAN_GRAFICOS_BROLL.md`, con tiempos sobre la TOMA-2. Hay 10 inserciones de B-roll; con la rejilla y el testimonio, ~42 %. Lleva 5 sólidos blancos, 2 negros, 5 flashes, 5 acercamientos, 5 gráficos y el CTA con TESTO.
- Películas bajadas de ClipCafe Pro a 3840×2160: 01 Doctor Strange y 08 Forrest Gump.
- Falta: IA01 espejo e IA02 metabolismo, que está generando el 06. Mientras tanto van como sólido gris con marcador.

### 04 · MOTION · ajustes del Director + EXPORT v1 (2026-12-11)
- **G3 y G5:** los diagramas van al 130 %, con la etiqueta a 57 px. Hay una opción nueva en `gf_webinar_lib.jsx`, `GFW.diagrama({escala})`, que ajusta los márgenes de 90 px según el ancho de la etiqueta. «Grasa y músculo» va en dos líneas.
- **G3:** el icono de «Presión» pasa a ser `28_presion_reloj-arena_icono_alfa.png`.
- **G2:** la zapatilla y el plato se quedan al 60 % bajo la ✕, que ahora es más fina (8 px, ±72).
- **IA01 e IA02 sustituidos:**
  - B03 es Toro salvaje (`03_seguia-igual_RAGING-BULL…`). Viene en 1,85, así que va al 100 % con x 1440 para encuadrar a LaMotta y no a la columna del espejo.
  - B09 es la pantalla del escáner (`09_metabolismo_IA_laboratorio-escaner.mp4`, desde 18,0 s).
  - Ya no queda ningún sólido gris.
- **SN2 «hora de Miami»:** entra entera (retraso entre palabras a 0), sin el «hora» suelto. «a las 6 de la tarde» se queda en el plano de Gabriel.
- **Export:** `05_EXPORTS/027_GABRIEL-FERNANDEZ_REEL_SEMANA-04_CASO-NELSON_v1.mp4`.
  - Render: aerender de AE 2026, plantilla «Best Settings» + «H.264 - Match Render Settings - 40 Mbps». Tardó 4 min 20 s (1618 frames).
  - Audio: loudnorm lineal en dos pasadas (de −18,8 a **−13,9 LUFS**, pico **−2,6 dBTP**), AAC a 320 kb/s y 48 kHz, con faststart.
  - Vídeo: 1080×1920, 25 fps, 64,72 s.
  - Queda el intermedio `_render_AE_027_v1_sin_limitador.mp4` (292 MB), sin borrar.
- **Frames del export:** `05_EXPORTS/CONTROL/027_v1_EXPORT_4frames.png`.

### 04 · MOTION · v2 (2026-12-11)
- **Proyecto:** `04_PROYECTOS/AE/027_CASO-NELSON_v2.aep`, guardado desde el v1 (que queda intacto). Montado desde `027_CORTES.json` v2 (62,12 s, 30 planos) con base → GFSubs → diagramar → testimonio → cámara → plan.
- **Subtítulos:** fuera «Entonces, ¿por qué digo eso?» y el arranque en falso. «y qué es lo que tienes que hacer» queda en un solo bloque, al 75 %.
- **Tiempos corridos** −1,16 s desde 40,86 y −2,60 s desde 55,52: sólidos 4–7, diagrama 5, B09, B10, CTA TESTO y cámara. El empuje Z4 desaparece con la frase. Copias del v1: `plan_027_v1.jsx`, `camara_027_v1.jsx`, `subs_027_v1.json`.
- **Tramos v2 del 03:** B01 desde 1.16, B05 desde 7.90 y B09 desde 18.54 al 97,5 % (el plano va de 18.38 a 21.08).
- **Uniones:** `GFW.uniones` lleva al corte los bordes a ≤3 frames, y `uniones_escenas.py` busca cambios de plano con umbral 0,12. No hay ninguno en el 027.
- **Música:** Stargazing (`musica_027.json`, generado con `musica_nivel.py`) a −22,1 dB, 41 claves, fade in 0,2 s y fade out 1,2 s.
- **Sólidos:** el texto se acerca de 100 a 108 % en 0,6 s y luego deriva.
- **Frames de control:** `05_EXPORTS/CONTROL/027_v2_AE_14frames.png`.
- **Export v2:** `05_EXPORTS/027_GABRIEL-FERNANDEZ_REEL_SEMANA-04_CASO-NELSON_v2.mp4`.
  - Render de 4 min 43 s, sin errores. Antes del limitador la mezcla daba −18,7 LUFS (música ≈19 dB por debajo de la voz).
  - Final: **−13,9 LUFS / −2,3 dBTP**, 62,12 s, 1553 frames.
  - Frames del export: `CONTROL/027_v2_EXPORT_8frames.png`. Intermedio borrado.

## v3 · Motion (04) · 2026-12-11 · montada, esperando el visto bueno de frames para exportar
- Proyecto `027_CASO-NELSON_v3.aep`, con `plan_027.jsx` y `testimonio_027.jsx`. Copias de la v2: `*_v2.jsx`.
- Planos cortos (11.68, 18.68, 43.32, 57.36): el plano anterior se alarga hasta que el sólido tapa del todo. Ya no queda ninguno.
- B-roll v3 del 03 (su tabla va en tiempos v1; pasada a la v2):
  - B05 y B09: Rocky IV, sin franjas, con relleno normal. B09 es el LED «1850» al 76 %, de 40.76 a 43.60.
  - B08: Gabriel en el remo.
  - B10: culturista en el escenario.
- Cierre: causa → efecto (`GFW.causaEfecto`, nuevo en la librería): testosterona → metabolismo, en ámbar.
- Iconos con su palabra: CARDIO 25.07, COMIDA 26.25, VIDA 27.85, presión 30.01.
- Zona segura:
  - rejilla de Nelson compactada, con sus subtítulos a 1370;
  - subtítulos del testimonio encima de la franja, a 1372.
- La pastilla «NORMAL» pasa a ámbar.
- Música SLAY! a −27.4 dB (`musica_027.json`; copia `musica_027_v2.json`).

## v4 · Motion (04) · 2026-12-11 · exportada
- Proyecto `027_CASO-NELSON_v4.aep`. La v3 se queda tal cual.
- **Sólidos:** sus subtítulos acumulaban el zoom del null «empuje» en cada pasada del plan (DISCIPLINA llegó al 283 % en vez del 150 %).
  - Restaurados con los valores de la v2.
  - `GF_SOLTAR` (librería y planes) suelta los hijos antes de borrar un padre.
  - `GFW.solido` centra el zoom en el bloque y ajusta cada línea a 960 px en su escala máxima.
  - Resultado: 7/7 sólidos dentro (`solidos_encaje.jsx`).
- **Testimonio de Nelson:** franja con degradado (calado 64, desenfoque 60, negro al 45 %) que tapa los quemados. El subtítulo va centrado sobre ella en vertical y en horizontal.
- **Proyecto a 16 bpc.**
- **Render:** sin MFR y con memoria limitada (`-mfr OFF 100 -mem_usage 30 60`). El primer intento se quedó sin memoria.
- **Export:** `027_…_v4.mp4`, −13,9 LUFS / −2,1 dBTP, 1553 frames, bt709. Frames en `CONTROL/027_v4_EXPORT_8frames.png`.
- **Música:** SLAY!; voz −18,7 LUFS; margen mediano 14 dB, mínimo 13,6 dB.
