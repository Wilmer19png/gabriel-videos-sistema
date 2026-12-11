# Noche 2026-12-11 · MODO SLEEP · formato webinar (008, 009, 027, 028)

El editor duerme. Hay que terminar y exportar los 4 reels sin preguntarle. Mañana manda correcciones.
Orden de trabajo: **027 → 028 → 008 → 009** (008 y 009 son anuncios).

## Referencias del formato (leer antes de nada)
- Catálogo: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/catalogo/index.html` (artefacto «Formato webinar: catálogo de lo nuevo»).
- Vídeos: `05_REFERENCIAS/REFERENCIAS_FORMATO-WEBINAR/REF-A_webinar.mp4`, `REF-B_webinar.mp4`.
- Reglas: `00_SISTEMA/CORRECCIONES.md` (todas; en especial las del 2026-12-11: 1080×1920, curva de cámara, navegador = Chrome del editor).

## Material
- Brutos 8K en `NNN_CAMARA_SLUG/01_BRUTOS/`; **intermedios 2160×3840 ProRes LT en `01_BRUTOS/2160/`** (usar estos, nunca el 8K). Secuencia y comps a **1080×1920**, 25 fps; el intermedio va al 50 % (margen para acercamientos).
- 027: solo la TOMA-2 (la TOMA-1_PREVIA es charla de preparación).
- Voz: la voz limpia la saca el 07 → `03_RECURSOS/AUDIO/NNN_VOZ_LIMPIA_TOMA-N.wav` (misma duración y sincronía que la toma). Si aún no está, se corta con el audio original y se cambia después en A1.

## Quién hace qué
| Paso | Chat | Notas |
|---|---|---|
| Transcripción | 01 | txt/SRT/JSON + notas del CTA (palabra a comentar, datos del webinar) |
| Voz limpia | 07 | podcast.adobe.com en el Chrome del editor |
| Corte | 02 | Premiere `NNN_SLUG_CORTES` 1080×1920. Ritmo del formato: plano medio de 2–3 s, sin silencios ni repeticiones. Saltos de Gabriel alternando dos encuadres (100 % y ≈112 %). Si Premiere se cuelga: no forzar, entregar la lista de cortes (JSON con in/out de la fuente) y el 04 monta en After. |
| B-roll + plan de gráficos | 03 | Criterio propio (autorizado esta noche): ~40–50 % del tiempo en B-roll. Películas desde **ClipCafe Pro** en el Chrome del editor (máxima calidad; descargas autorizadas esta noche), B-roll de Gabriel (`03_RECURSOS_GABRIEL`), y B-roll IA pidiéndoselo al 06 (Higgsfield, solo modo unlimited). Una película puede durar 2–3 frases. Marcar en el plan: 4–6 **sólidos blancos** (frase pivote, entran con Bloques), 2–4 **sólidos negros** (entran con Flash, datos del webinar), Flash en cortes película→Gabriel, gráficos (diagrama de flujo numerado, fila de iconos, rejilla de clientes 2×2), acercamientos de cámara en frases clave, y el CTA. |
| Iconos / B-roll IA | 06 | Higgsfield unlimited en el Chrome del editor; si pide créditos, parar y seguir sin ese clip (sólido de color + marcador). |
| Motion + export | 04 | Un .aep por reel. Subtítulos GF de siempre; sólidos con texto negro/blanco y empuje lento del texto; Bloques/Flash del plugin; cámara con null en Z y curva **arranque rápido + cola larga** (1.ª clave salida ≈10–15 %, 2.ª entrada ≈85–95 %); CTA webinar con caja de comentario estilo Instagram que escribe la palabra. Export desde After con aerender + limitador (−14 LUFS, −1 dBTP): `05_EXPORTS/NNN_GABRIEL-FERNANDEZ_REEL_SEMANA-XX_SLUG_v1.mp4` (semana por confirmar → usar SEMANA-04). |
| Revisión | Director | frames de control antes de exportar |

## CTA (orden de las referencias; datos reales según la transcripción)
«este domingo» (sólido blanco) → «a las 6 de la tarde / hora de Miami» (sólido negro) → «masterclass … totalmente gratis» → «para las primeras **200** personas que se registren» → caja de comentario «Añade un comentario…» que escribe la palabra (p. ej. TESTO) y aparece la flecha azul → «te envío el enlace por DM».

## Al terminar
Guardar todo, resumen en `RESUMEN_NOCHE_2026-12-11.md`, git push, **cerrar After y Premiere guardando**, apagar el PC.

## Para revisar por la mañana (dudas que no frenan)
- 028: Gabriel dice en cámara una **garantía de devolución** («te devolvemos tu dinero, somos los únicos…») y un **cupo de 200 personas**. Se dejan tal cual las dijo (v2 de la garantía); el editor confirma que están aprobadas (ADN §10).
- 027: no menciona cupo, así que en su CTA no va «primeras 200 personas».
- 008 y 009: Adobe ya mejoró la voz, pero Chrome bloquea la descarga automática de podcast.adobe.com (permiso que da el editor). Esta noche llevan una **voz provisional** (ffmpeg: highpass + afftdn; llega 25 ms tarde, compensado en A1 por el 02 — a1.desfase_compensado_s en los JSON) `NNN_VOZ_LIMPIA_TOMA-1_PROVISIONAL.wav`. Mañana: permitir descargas en Chrome → el 07 baja las de Adobe → se cambia A1 con los mismos in/out y se re-exporta.
- Higgsfield: el modo unlimited de la cuenta solo cubre **imagen** (Seedream). Todo el **vídeo** IA cobra créditos (Seedance 2.5 = 80; hay 0,68) o un pase aparte de pago. No se aceptó ningún cobro: el B-roll IA de esta noche son fotos fijas animadas en After (IA01 espejo, IA02 metabolismo). Decidir si se quiere vídeo IA (pagando) o seguir con fotos animadas.
- 009 (≈0:46,7 de la toma): Gabriel dice algo como «bajarte entre libras / bajar 30 libras en un mes»; Whisper sin pista oye «bajarte entre libras» (0,87). Sin confirmar la cifra, el subtítulo va **sin número** («bajar libras en un mes») y el descarte como «Bajar de peso rápido». Escuchar y poner la cifra si la dice.
- 028: sin el testimonio de Edgar (no estaba transcrito); etiqueta «Experto» (no «Experto en transformación»).
