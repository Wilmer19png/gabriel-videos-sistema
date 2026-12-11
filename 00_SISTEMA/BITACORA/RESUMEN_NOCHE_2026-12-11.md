# Resumen de la noche 2026-12-11 · MODO SLEEP · formato webinar

## Exportados (v1, revisados por el Director frame a frame)
| Reel | Archivo (en `02_PRODUCCION/<reel>/05_EXPORTS/`) | Dura | Voz |
|---|---|---|---|
| 027 CASO-NELSON | `027_GABRIEL-FERNANDEZ_REEL_SEMANA-04_CASO-NELSON_v1.mp4` | 64,7 s | Adobe (limpia) |
| 028 DE-XL-A-M | `028_GABRIEL-FERNANDEZ_REEL_SEMANA-04_DE-XL-A-M_v1.mp4` | 74,1 s | Adobe (limpia) |
| 008 EL-LUNES-EMPIEZO (AD) | `008_GABRIEL-FERNANDEZ_REEL_SEMANA-04_EL-LUNES-EMPIEZO_v1.mp4` | 67,0 s | **provisional** (ffmpeg) |
| 009 PARA-QUIEN-NO-ES (AD) | `009_GABRIEL-FERNANDEZ_REEL_SEMANA-04_PARA-QUIEN-NO-ES_v1.mp4` | 55,3 s | **provisional** (ffmpeg) |

Todos a 1080×1920, 25 fps, −14 LUFS, exportados desde After (aerender + limitador). Semana puesta como SEMANA-04 (por confirmar).

## Lo que lleva el formato
Subtítulos GF, sólidos blancos (Bloques en diagonal) y negros (Flash) con dato clave, empujes de cámara con la curva arranque rápido + cola larga, diagramas de flujo glass numerados, rejillas antes/después (Nelson, Edgar), filas de iconos, CTA: 027/028 con caja de comentario «TESTO»; 008/009 (anuncios) con botón «REGÍSTRATE» + flecha. Películas de ClipCafe Pro en 4K (15 descargas de 100) + B-roll de Gabriel + clip IA propio del laboratorio.

## Pendiente de ti (por la mañana)
1. **Voz de Adobe del 008 y 009**: ya están mejoradas en podcast.adobe.com, pero Chrome bloquea la descarga automática. Permite las descargas de podcast.adobe.com en tu Chrome → el 07 las baja → el 04 cambia la voz con `scripts/voz_NNN.jsx` (sin rehacer nada; medir desfase) y se re-exporta. La provisional llega 25 ms tarde y está compensada.
2. **028**: confirma que la **garantía** («te devolvemos tu dinero») y el **cupo de 200 personas** están aprobados. Ahora van solo en subtítulo normal, sin énfasis.
3. **009 (≈0:46,7 de la toma)**: Whisper oye «bajarte entre libras»; no se pudo confirmar «30 libras». El subtítulo va **sin cifra** («bajar libras en un mes») y el descarte dice «Bajar de peso rápido». Escúchalo y se pone la cifra si la dice (una línea en `subs_009.py`).
4. **Higgsfield**: el modo unlimited solo cubre imagen; el vídeo IA cobra créditos. No se pagó nada. Decide si quieres vídeo IA de pago.
5. **SEMANA-XX** de los nombres: puse 04.

## Incidencias
- Los FLAC fallaban en Adobe Podcast; con MP3 funcionó (sale MP3 128k → se pasa a WAV).
- A las 03:24 el PC se quedó sin RAM (AE 12,5 GB + Premiere 4,4 GB). Se guardó y cerró Premiere; el render siguió. El 04 ahora purga AE antes de cada render.
- 008: se quitaron dos sólidos negros con relleno («un poco», «también tiene») y se re-exportó.
- Descartado: testimonio de Edgar en el 028 (no transcrito); fotos IA fijas (cambiadas por vídeo real).
