# 052 · MENTIRA-MAS-GRANDE-FITNESS

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana:
- Material: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/01_BRUTOS/`
  - 052_REEL_MENTIRA-MAS-GRANDE-FITNESS_TOMA-1.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ · b-roll ☑ (plan) · montaje ☑ (v1, sin exportar) · revisión ☐ · export ☐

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
## B-roll
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/052_POV_MENTIRA-MAS-GRANDE-FITNESS/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-1).
- 14 gráficos encima, sin sólidos: lista tachada "comer cada 3 h / cardio diario" (X en «forma») → check-list "2–3 comidas / cardio largo 1×/semana" → gráfica de línea insulina + picos de cortisol → chips "empresarios · ejecutivos · profesionales" → tarjeta de perfil IG → **CTA "Seguir @gabrielfernandezreal" encima del índice levantado (0:41:18–0:43:15, clic en 0:41:23; botón en x≈30 %, y≈23 %, sin tapar la cara)**.
- B-roll: solo 1 ventana glass pequeña con Gabriel brindando (`03_BROLLS/LIFESTYLE/BRINDANDO/ed9c0e4aa51547af8434873f4ac0ccd0.MOV`) en "cenas de negocio, alcohol". La toma no se corta.
- Subtítulos especiales: V5 "¿Cuál es la / MENTIRA MÁS GRANDE / del fitness?", V7 "3 horas", V3 "la mejor / CONDICIÓN FÍSICA", V3 con el handle.
- Iconos que faltan: reloj, caminadora, plato, avión (ver `04_PLANTILLAS/ICONOS/FALTANTES.md`). SFX: X, primer ✓ y clic del CTA.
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
