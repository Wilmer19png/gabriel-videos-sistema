# 056 · SUENO-Y-CAFEINA

- Tipo: POV (confirmado por el editor 2026-12-07)
- Semana: 03 (export: 056_GABRIEL-FERNANDEZ_REEL_SEMANA-03_SUENO-Y-CAFEINA_v3.mp4)
- Material: `02_PRODUCCION/056_POV_SUENO-Y-CAFEINA/01_BRUTOS/`
  - 056_REEL_SUENO-Y-CAFEINA_TOMA-1.MOV
- Estado: ingesta ☑ · transcripción ☑ · corte ☑ · b-roll ☑ (plan) · montaje ☑ (v1, sin exportar) · revisión ☐ · export ☐

## Transcripción
- Archivos: `02_PRODUCCION/056_POV_SUENO-Y-CAFEINA/02_TRANSCRIPCION/TOMA-1/` (txt, json, SRT palabra y bloques, texto_subtitulos.txt) + `02_TRANSCRIPCION/notas_transcripcion.md`.
- POV pregunta/respuesta, 1 toma, voz 0:00,96–1:01,5 (≈ 60 s; ≈ 50–53 s sin silencios). Tema: Gabriel duerme ~7 h, toma 300–400 mg de cafeína solo de 8 a. m. a 2 p. m. para no subir el cortisol ni arruinar la recuperación nocturna, que es cuando se fabrica la testosterona; cierre: balance entre lo que demandas y lo que te recuperas, "Ahí está la clave".
- Corregido (sin tocar tiempos): dormís→duermes, dormo→duermo, clase→clave, puntuación y ¿? de la pregunta 5. Sin tomas repetidas; apretar redundancias opcionales ("de la tarde" ×2, "durante esa recuperación") y 3 silencios de ~1,5 s.
- Pendiente del editor: no hay CTA hablado; confirmar "duerma/duermas 6 horas"; rotular los 300–400 mg como hábito de Gabriel, no como dosis recomendada.
## Corte
_Agente cortador · 2026-12-07 · TOMA-1 (única, 4K) · POV = corte mínimo._
- Premiere: bin `01_REELS/056_SUENO-Y-CAFEINA/{01_BRUTOS,02_SECUENCIAS,03_AUDIO,04_BROLL}`. Secuencia `056_SUENO-Y-CAFEINA_CORTES` (id b4ae1c98-2fc3-4fdd-885d-6ab29fd72523): 1080×1920, **30 fps exactos**, V1/A1.
- **Escala:** la toma es 3840×2160 rotada (2160×3840 vertical) → **Movimiento › Escala 50** = cuadro 1080×1920 exacto, sin bordes (comprobado en frame de control).
- **Un solo tramo, sin cortes intermedios:** origen 0,867 s (0:00:26) → 61,700 s (1:01:21, exclusivo). **Duración final 1825 f = 60,833 s (1:00:25).** Secuencia = origen − 0,867 s.
  - Inicio: 3 fotogramas antes de «Hey» (voz desde 0:00:29).
  - Final: 4 fotogramas tras «clave.».
- **Equivocaciones revisadas (ninguna cortada):**
  - «…y las 2 de la tarde. Después de las 2 de la tarde yo…» (16,0–17,8 s): habla rápida y continua, sin pausa ni palabra rota → la repetición es de discurso (retoma la idea), no un arranque en falso.
  - «durante esa recuperación» y los silencios de ~1,5 s: se quedan (regla POV).
  - Palabras de confianza baja revisadas por energía: voz real.
- Volumen: fotogramas clave de Volumen › Nivel en el clip de A1 (rampa de 2 fotogramas en el valle entre frases). Ganancia = −4,5 dB − pico **estéreo** de la frase (se mide por canal: `volumen_frases.txt` mide en mono `-ac 1` y se queda corto; por eso algunas cifras difieren de la columna «ganancia»). **Compensación 0 dB** (el +3 dB del 055 no aparece en secuencias nuevas, comprobado por render).
- Limitador: **Limitador forzado** en la pista A1, Amplitud máxima −3 dB (valor interno 0,97; la escala es dB = 100·(n−1)), Amplificación de entrada 0 dB.
- Ganancias (desde origen → dB): 0 → −3,4 · 3,37 → +14,5 · 5,2 → −2,2 · 7,7 → +1,9 · 10,0 → +11,1 · 15,633 → +9,4 (frases 5 y 6 unidas, sin valle) · 20,87 → −2,4 · 23,57 → +1,4 · 30,42 → +2,6 · 37,37 → −2,9 · 40,633 → +6,0 · 47,4 → −3,4 · 50,13 → +4,1 (frases 13 y 14 unidas) · 54,57 → +2,5 · 60,8 → +5,3. 29 claves.
  - Fronteras elegidas a mano con el volcado de energía (el ruido de fondo de la calle está en ≈ −38 dB, no hay silencios plenos).
- **Verificado en render:** frases entre −4,5 y −5,1 dB de pico.
- **Marcadores (16):** CORTE 1 · ¿cuántas horas duermes? · CIFRA 7 horas · ¿cuántos cafés? · CIFRA 300–400 mg (hábito, no dosis) · CIFRA de 8 a. m. a 2 p. m. · después de las 2 evito la cafeína · cortisol · rutina nocturna · CIFRA aunque duerma 6 horas · buena recuperación · fabrica la testosterona · balance demanda/recuperación · energía mental y física · Ahí está la clave · CORTE 2.
- Dudas: (1) donde se sube a Gabriel +9 a +14,5 dB también sube el ruido de la calle → valorar «Mejorar voz»/reducción de ruido antes del export. (2) Confirmar «duerma/duermas 6 horas».
## B-roll
- 2026-12-07 · curador-broll · Plan completo: `02_PRODUCCION/056_POV_SUENO-Y-CAFEINA/03_RECURSOS/PLAN_GRAFICOS_BROLL.md` (TC de la TOMA-1).
- Gabriel camina y la cámara le sigue → gráficos fijos en la mitad izquierda (el del café con seguimiento de la mano): dormir 0→7 h → contador 300–400 mg "mi rutina" (hábito de él, no dosis) → barra de tiempo 8 AM–2 PM y tachado después de las 2 → curva de cortisol (baja / se dispara si arruinas la noche) → batería de recuperación "6 h" → cadena Dormir → Testosterona ← Entrenamiento → balanza Demanda / Recuperación que se equilibra en «la clave».
- B-roll: ninguno por defecto (la toma ya le muestra con su café); opcional `03_BROLLS/NUTRICION-Y-COMIDAS/BEBIDAS-PARA-LLEVAR/IMG_8418.MOV` (lleva marca de cafetería).
- Subtítulos especiales: V5 "HORAS", V7 "300–400 mg", V3 "TESTOSTERONA", V12 "LA CLAVE".
- Icono que falta: mancuerna; `cafe_pocillo.png` existe en `04_PLANTILLAS/AE/(Footage)` (copiar a ICONOS). Sin CTA. SFX: 7 h, mg, «clave».
## Montaje y motion
- 2026-12-07 · montajista-motion · **v1** en `04_PROYECTOS/AE/056_SUENO-Y-CAFEINA_v1.aep`, comp `056_MAIN` (1080×1920, 30 fps, 60,83 s).
  - Toma 4K (3840×2160 rotada, 59,94 fps) escalada al **50 % = cuadro**, igual que en Premiere.
  - Un tramo: origen 0,867–61,700 → comp 0 (comp = origen − 0,867). Sin render ni export.
- Scripts en `04_PROYECTOS/AE/scripts/`: `subs_056.py` (→ `subs_056.json`), `graficos_056.jsx`, `montar_056.jsx` (en After: `NUEVO_056 = true` crea el proyecto, `false` lo rehace).
- Subtítulos: 51 bloques GF «Subida larga» (V1 47 · V5 1 · V7 1 · V3 1 · V12 1), línea en **Y = 1100**.
  - Su cara llega más abajo que en los otros reels (y≈600–910), así que las líneas de arriba no suben de Y−120.
  - Diagramados:
    - V5 «¿cuántas / HORAS / duermes al día?»;
    - V7 «alrededor de / 300 – 400 / mg de cafeína»;
    - V3 «fabrica la / TESTOSTERONA»;
    - V12 «ahí está / **LA CLAVE**» (215 %, y 560) detrás de Gabriel con roto: mate RVM a resolución 4K completa `ROTO/TOMA-1_B_3636-3698_mate.mov`.
- Gráficos glass **fijos arriba a la izquierda** (centro 300, 570; x 100–500, y≈400–760: calle, árboles, cielo).
  - Gabriel camina por la mitad derecha y gesticula a la izquierda a la altura del pecho y la cintura.
  - En la mano lleva **el móvil, no un vaso**, así que no hay mano que seguir; el #3 del plan va fijo.
  - Sin sólidos.
  1. Contador 0 → 7 «horas» con icono dormir (glow morado), en «horas» 4,30.
  2. **Cafeína como hábito de él:** contador 300 → 400 «mg» con la taza `ICONOS/cafe_pocillo.png` y la etiqueta «mi rutina» (glow ámbar), 11,92–12,68. Nunca como dosis recomendada.
  3. Barra de tiempo 6 AM–10 PM «Mi ventana de café»:
     - 8 AM–2 PM se ilumina en ámbar (14,60–16,30);
     - en «evito» 18,34, el tramo de 2 PM → noche se pone en rojo con una X.
  4. Gráfica de cortisol (icono cortisol): la curva baja hacia la noche en «cortisol» 28,86 y se dispara de noche con la luna en «arruinas» 31,16.
  5. Batería de recuperación que se llena en «recuperación» 35,84–36,40, con «6 h».
  6. Cadena Dormir → Testosterona ← Entrenamiento (41,18 / 43,78 / 46,33) → **ICONO PENDIENTE: mancuerna** (hueco + marcador).
  7. Balanza DEMANDA / RECUPERACIÓN:
     - se carga con «+ Entreno» 53,51, «+ Energía mental» 57,07 y «+ Energía física» 57,77, y se inclina;
     - en «recuperarse» 59,83 se equilibra;
     - **sale en «Ahí» 60,83 para no pisar LA CLAVE**.
- SFX (−15 dB): 7 h en 4,30 · mg en 12,68 · «la clave» en 61,17 (impacto).
- Cámara: null + cámara 35 mm, solo Z, easing, golpes cortos (el plano ya se mueve) en HORAS, 300–400, TESTOSTERONA y LA CLAVE. Motion blur apagado.
- Sin CTA (no lo dice). B-roll: ninguno (el opcional del plan lleva marca de cafetería).
- Control: `control_v1/056_v1_control_sheet.png` (1,6 · 4 · 12,3 · 17,6 · 28,6 · 31,2 · 35,7 · 45,6 · 57,3 · 60,4 s de comp).
  - Revisado: cara libre, márgenes de IG, sin sólidos, sin solapes.
  - Corregido en la revisión: subtítulos de Y 1000 a 1100 (las líneas de arriba de V5, V7 y V3 rozaban la barbilla); se escalonaron las etiquetas de la cadena, que se pisaban; LA CLAVE de 230 a 215 %.
- **Corrección de legibilidad (Director, 2026-12-07):** la toma es muy clara y varios subtítulos blancos casi no se leían («7 horas promedio», «300 – 400», «yo evito», «tengas buena recuperación», «haciendo en el entrenamiento», «ahí está»). Script `scripts/legibilidad_056.jsx`; `montar_056.jsx` lo llama siempre. Sin cajas ni sólidos.
  - **Toma** (y su copia «ROTO · persona»): Sombras/iluminaciones con las altas luces a 30 (auto no), Niveles con los blancos de salida en 0,88 (−12 %) y gamma 0,97, viñeta CC 35.
  - **Subtítulos** (solo este reel): la «Sombra paralela» del motor GF pasa a negra 58 %, distancia 1, suavizado 30, más «GF · Resplandor legibilidad»: sombra negra a distancia 0, suavizado 70, 28 % (resplandor exterior difuso), porque la sombra sola no bastaba sobre el suelo blanco. Sin trazo.
  - Hoja de control repetida con los mismos 10 tiempos: todo se lee.
- **Para el editor:**
  - pendiente confirmar «duerma / duermas 6 horas» (el subtítulo dice «duerma», como lo dice él).
## Correcciones del editor
## Export

## Decisiones del Director · 2026-12-07 (mandan sobre lo de arriba)
- POV: **corte mínimo**. No se quitan silencios ni muletillas naturales; solo errores/arranques en falso y aire antes de la primera palabra y después de la última. Cortes al fotograma con `02_TRANSCRIPCION/TOMA-N/mapa_calor.txt` (valle de energía).
- Volumen: picos de voz entre −6 y −3 dB, dos voces igualadas → ganancia por frase en `02_TRANSCRIPCION/TOMA-N/volumen_frases.txt` (columna "ganancia"), limitador a −3 dB.
- Gráficos: formato `CONOCIMIENTO/FORMATO_POV_GRAFICOS_ENCIMA.md` (pequeños, encima de la toma, sin sólidos). No rotular nombres de programas que no dice.
- Toma única (TOMA-1). **Volumen: Gabriel ~13 dB por debajo del interlocutor** → +5 a +16 dB frase a frase (0:03,4 y 0:10,0 las peores).

## Correcciones
- 2026-12-07 · Dynamic Link: la v1 se hizo en un .aep suelto (reconstruye el corte en After). Regla nueva: pasar la comp FINAL a Premiere por Dynamic Link (`NNN_SLUG_v1`). Pendiente de convertir.
- 2026-12-07 · El editor alargó «mantener tu cortisol» (27.4→29.567) y puso «bajo control.» debajo a 148 px, mismo ancho, interlineado apretado. Regla general guardada.
- 2026-12-07 · Aplicada la regla «alargar la de arriba y apilar el remate» en las ★ que caben (ver `02_PRODUCCION/CANDIDATAS_APILAR_052-056.md`).
- 2026-12-07 · Proxy para aligerar After: `01_BRUTOS/PROXIES/056_REEL_SUENO-Y-CAFEINA_TOMA-1_PROXY.mov` (1080×1920, ProRes 422 Proxy, 59,94 fps CFR, frame rate igualado al original). Conectado al footage del .aep (usar proxy ON). Al render final: apagar el proxy.
- 2026-12-07 · Editor: «al día?» alineado a la derecha con «¿Cuántos cafés tomas» (x 709, 200 px) y máscara de degradado en la línea de arriba (Sumar, borde inferior ≈7 px sobre la base, calado 18). Reglas guardadas.
- 2026-12-07 · Editor: mejorar el glass al estilo de su referencia (borde de luz, mancha de color, reflejo, light sweep); la taza con fondo negro no sirve (recortar o regenerar); el 056 llevará B-roll (escenas de películas). Se trabaja solo el 056 hasta perfeccionarlo. Pendiente: video de referencia (franja naranja + B-roll) y transiciones del plugin.
- 2026-12-07 · Editor: unió «entre las / de la mañana» con el 8 aparte a 332 px a la derecha (texto a 90 px alineado a la derecha, x≈727; bases 1102/1169; 8 con base 1181). Dice que «y las 2 de la tarde» va igual. Regla guardada.
- 2026-12-07 · Editor (bloque 2, V5): «¿cuántas» a la izquierda (x 540→293, y 980→987) y «duermes al día?» a la derecha (x 540→663, y 1250→1226) de HORAS, en diagonal y pegadas; tamaños sin cambio. «Regla para todos» → guardada (Revisor de diagramación).
- 2026-12-07 · Editor juntó «yo evito» + «la cafeína a toda costa». Director: arreglado el keyframe suelto del null de la tarjeta (19.867 s, lo creó al mover el gráfico) y tarjeta «Mi ventana de café» ensanchada a 740 px (x 182–922), en caja con el bloque, debajo a ~30 px (null 552,1334). Regla guardada. Proyecto guardado.

## Montaje v2 · 04 · MOTION (2026-12-07) · `04_PROYECTOS/AE/056_SUENO-Y-CAFEINA_v2.aep`
### §1 Diagramación (hecho, guardado, sin exportar)
- Trabajado **en sitio** con `scripts/diagramacion_v2_056.jsx` (no se rehízo con `montar_056`). Cada bloque partido conserva el motor GF: un marcador por palabra, la capa empieza en su primer marcador y las curvas «GF · Curva aparición/movimiento» se desplazan a ese marcador.
- **Sin tocar** (corregidos por el editor): 02 V5 «¿cuántas / HORAS / duermes al día?», 07/08 «¿Cuántos cafés tomas / al día?», 10 V7 «alrededor de / 300 – 400 / mg de cafeína», 11/12 «entre las / de la mañana / 8», 15/16 «yo evito / la cafeína a toda costa», 23/24 «mantener tu cortisol / bajo control.», 50 «recuperarse.».
- Cambios:
  - **13 «y las / de la tarde. / 2»**: mismo esquema que el «8» (texto 90 px alineado a la derecha en x 727, bases 1102/1169; «2» a 332 px, borde izquierdo 739, base 1181).
  - **26 «arruinas tu / rutina nocturna,»**: escalonado, pequeña arriba (90) pegada al borde izquierdo de la grande (132 px), interlineado pegado.
  - **28 «que aunque duerma / 6 / horas,»** → **palabra en el hueco**: «6» a 440 px, «horas,» (90) dentro de la abertura de arriba a la derecha del 6.
  - **35 V3 «fabrica la / TESTOSTERONA»**: interlineado pegado (la pequeña casi toca la mayúscula) y alineada al borde izquierdo de la grande (+10 px).
  - **38 «haciendo en el / entrenamiento.»**: diagonal inversa (pequeña arriba a la derecha, grande 140 px).
  - **43 «Tiene que haber un / balance»**: «balance» a 245 px en **ámbar #F5A800** (provisional), pequeña (82) arriba pegada al borde izquierdo.
  - **51 «LA CLAVE»** en **ámbar** (2.º y último ámbar del reel).
- Control: `control_v1/056_v2_s1_sheet.png` (1,6 · 14,8 · 15,85 · 19,5 · 29,3 · 31,85 · 34,9 · 43,4 · 46,55 · 51,5 · 60,7 s). Cara libre, márgenes IG, nada se pisa.
- Nota: en 28 la batería de arriba también dice «6 h»; si sobra, quitar la etiqueta de la batería.

### Franja (PROPUESTA, no hecha: espera el visto bueno)
Rectángulo recto ámbar #F5A800 (provisional) detrás de la línea grande, texto negro, aparece de golpe con su ancho final y las palabras entran dentro.
1. **Gancho** (0:01): «¿cuántas / **HORAS** / duermes al día?» → franja detrás de HORAS (es un bloque corregido por el editor: solo se añade la franja, sin mover nada).
2. **Idea central** (0:28): «mantener tu cortisol / **bajo control.**» → franja detrás de «bajo control.» (también corregido por el editor; mismo criterio).
3. **Cierre** (0:51): «Tiene que haber un / **balance**» → «balance» pasa de texto ámbar a franja ámbar con texto negro.
- Alternativa al 1: «¿Cuántos cafés tomas / **al día?**».

### §2 Gráficos (hecho, guardado, sin exportar)
- **Balanza RECHAZADA, fuera** (las 13 capas `GFX · 07 balanza…`).
- **Horizonte de pasos** (`scripts/horizonte_056.jsx` → plantilla nueva `PL_HORIZONTE_PASOS`, `04_PLANTILLAS/AE/scripts/gf_horizonte_lib.jsx`), 52,40–59,94 (sale antes de LA CLAVE):
  - cresta a la izquierda (x 330, y 480; arco R 2600): Gabriel camina por la mitad derecha con la cabeza en y≈520–780, así que el icono y el texto quedan al lado de la cabeza;
  - borde de luz + brillo difuso, halo que «respira», **veladura gris transparente** bajo el arco (sin fondo negro);
  - **Gabriel con roto delante** del arco: mate nuevo `ROTO/TOMA-1_C_3190-3650_mate.mov` (461 fotogramas, 4K, comprobado), capas `ROTO · persona/mate · 07 horizonte`;
  - pasos: 52,64 pesa «cuánto / entrenas» · 55,88 **cerebro PENDIENTE** «energía / mental» (círculo vacío + marcador) · 56,56 rayo «energía / física» · 58,96 luna «dejarlo / recuperarse» (entra rodando por el arco).
  - Pesa, rayo y luna son iconos vectoriales negros dibujados en la plantilla. El cerebro lo hace 06 · ICONOS (negro sólido, fondo blanco).
- **«Mi ventana de café» → glass v2** (`scripts/cafe_v2_056.jsx` → `gf_glass_v2_lib.jsx`, `GFGlassV2`): cuerpo oscuro al 70 %, borde de luz en las esquinas de arriba a la izquierda y abajo a la derecha, mancha ámbar difusa detrás, reflejo en la esquina y CC Light Sweep al entrar.
- **Taza con fondo negro fuera** de las tarjetas 03 y 02 (misma regla) → hueco punteado + marcador «ICONO PENDIENTE: taza de café nueva sin fondo negro (06 · ICONOS)».
- **Palabra + icono + punto** (`scripts/palabra_icono_056.jsx` → plantilla nueva `PL_PALABRA_ICONO_PUNTO`, `gf_palabra_icono_lib.jsx`) en el V7 «alrededor de / **300 – 400** / mg de cafeína». Es un bloque del editor, así que no se movió su texto, solo se añadieron piezas:
  - baldosa glass blanca con taza negra sobre la esquina de arriba a la izquierda del «3» (la derecha la ocupa «alrededor de»), con pop en «300» (11,07);
  - línea desde el borde izquierdo a la altura de «mg de cafeína», dibujada en 12,55–12,88, con el punto antes de «mg».
  - Alternativas («cortisol» y «cafeína» están en bloques corregidos por el editor): «rutina **nocturna**» con luna. Confirmar.
- Control: `control_v1/056_v2_s2_sheet.png` (11,12 · 13,2 · 14,3 · 19,5 · 52,55 · 53,5 · 56,2 · 57,5 · 59,15 · 59,6 · 60,5 s).
- **Pendiente de otros chats:**
  - 06 · ICONOS: cerebro y taza;
  - 03 · B-ROLL: películas, 1 cada ≈20 s, para que las apruebe el editor.
- **§0 sin tocar:** la corrección de color de la toma (`GF · Toma · altas luces / niveles / viñeta`) sigue sobre el material SDR y quizá sobra; decidirlo al ver el v2 en pantalla.

### Revisión del Director (s1/s2) + notas del editor · 04 · MOTION (2026-12-07)
- Balanza (51,5 s): no queda ninguna capa; la hoja s1 era anterior a quitarla.
- «entre cuánto» (52,55 s): correcto según la transcripción («balance entre cuánto tú entrenas…»); a esa hora solo han entrado las primeras palabras (revelado palabra a palabra).
- «alrededor de» subido 16 px sobre «300 – 400».
- Horizonte: iconos PNG 19/20/21/22 (_alfa), sin círculo: grandes, blancos translúcidos DETRÁS del texto; arco bajado (cy 640) para pasar detrás del rostro, roto delante; veladura 75 %. `horizonte_056.jsx` + `gf_horizonte_lib.jsx` (opción `detras`).
- Café: taza 18 grande detrás de «alrededor de / 300 – 400» con máscara de degradado (fuera la baldosa); taza 18 en «Mi ventana de café»; tarjeta 02 sin hueco. `cafe_taza_056.jsx`. El icono 23 (nube-rayo) no se ha usado.
- Cortisol rehecho sin rojo ni recuadro: curva blanca suave con brillo, área, punto, luna y subida en ámbar en «rutina nocturna». `cortisol_v2_056.jsx`.
- «arruinas tu / rutina nocturna»: pegados (base 1088) con máscara de degradado en la línea de arriba.
- Batería: baldosa blanca con luna en la esquina + rayo de carga al decir «recuperación».
- Cadena Dormir → Testosterona ← Entrenamiento: sin recuadro, ×1,6, a la altura del rostro y detrás de Gabriel (roto `ROTO/TOMA-1_D_2440-2850_mate.mov`); pesa 19 en Entrenamiento. `cadena_roto_056.jsx`.
- Cámara: todas las capas visibles en 3D; 9 zooms al rostro (null en X/Y/Z, ease 75 %, sin motion blur). `camara_056.jsx` (correr SIEMPRE al final, tras cualquier script que cree capas).
- Hojas: `control_v1/056_v2_s3_sheet.png` (tiempos del Director) y `056_v2_s3b_sheet.png` (notas del editor). Sin exportar.

### Correcciones del editor, ronda 3 · 04 · MOTION (2026-12-07)
- **Café (11–14 s):** quitada la tarjeta 02 «mi rutina 300/400 mg». La taza va dentro de una baldosa glass v2 (`cafe_baldosa_056.jsx`; para cambiar la taza: `CAFE_TAZA=ruta` y repetir el script).
  Ya usa la `18_cafe_taza_icono_alfa.png` nueva de 06 · ICONOS (14:57).
- **Cortisol (27,4–33,6 s):** la gráfica va en una ventana glass v2 con bordes, sin velo oscuro, y Gabriel recortado con roto delante (`cortisol_ventana_056.jsx`, roto `TOMA-1_E_1690-2070`).
  Orden de ejecución: `cortisol_v2` → `cortisol_ventana`.
- **Horizonte:** cada icono va dentro de un círculo blanco sobre la cresta, con texto arriba y texto abajo (`gf_horizonte_lib`, opción `textoPartido`). Pop sin rebote.
  - Iconos: 21 y 22 nuevos (glifo negro).
  - 19 y 20: 06 · ICONOS los movió a `_ANTIGUOS_FONDO_BLANCO` y todavía no ha entregado los nuevos. Mientras tanto, el proyecto apunta a esas copias antiguas. Cuando lleguen: Reemplazar material.
- **Suavizado:** `04_PLANTILLAS/AE/scripts/gf_suavizar.jsx` (ease ≥ 75 %): 229 claves, 5 rebotes fuera, 8 comas finales fuera. No queda ningún texto que termine en coma.
- **B-roll de películas** (`broll_huecos_056.jsx`): 3 huecos con comp de espera «BROLL · NN · … (PENDIENTE)», cada uno con su transición.
  - Huecos: 01 7,72–8,66 · 02 17,20–19,20 · 03 34,90–36,50.
  - Entrada: glitch negativo, 9 fotogramas (Invertir + salto de Transformar). Salida: flash blanco de 2 fotogramas.
  - El clip se mete DENTRO de la comp de espera.
- **Cámara:** `camara_056.jsx` siempre se corre AL FINAL, después de cualquier script que cree capas. Las capas TRANS vuelven a 2D.
- **Pendiente:**
  - rediagramar «que aunque duerma / 6 / horas» (espera la `GUIA_DIAGRAMACION_REFERENCIAS.md`);
  - meter los clips de B-roll;
  - iconos 19 y 20 nuevos.
- Detalle conocido: a los 46 s, «Entrenamiento» (cadena) queda detrás de la cabeza por el roto.
- Hoja de control: `control_v1/056_v2_s4_sheet.png`.

### Diagramación con GUIA_DIAGRAMACION_REFERENCIAS.md · 04 · MOTION (2026-12-07, hoja s5)
- **28 «que aunque duerma / 6 / horas»** (`scripts/cifra_6horas_056.jsx`), regla de la cifra:
  - 6 a 500 px (×5,6), con contador 0→6;
  - «horas» a 108 px, pegada abajo a la derecha con la base común;
  - enlace a 60 px con el ancho exacto del bloque (caja de 502 px) y pisando la cima del 6 (−6 px);
  - sin coma.
- **26 «arruinas tu / rutina nocturna»:** la pequeña sube y queda a −4 px de la altura de mayúsculas de «rutina». Máscara «GF · degradado base» apagada (modo Ninguno): ya no hace falta y tapaba la mitad de abajo.
- **Repaso con la lista de comprobación §8** (`scripts/revision_guia_056.jsx`, sin tocar 02, 07/08, 10, 11/12, 13, 15/16, 23/24 y 50):
  - 01 «Hey / Gabriel»: V3 de entrada del POV (90/198 px), sin coma.
  - 03+04 «Yo duermo unas / 7 / horas promedio»: cifra a 495 px (×5,5) con contador; unidad en 2 líneas a 90 px con base común; enlace a 90 px con el ancho del bloque (605 px), que ya entra en su sitio. Sin punto.
  - 35 «fabrica la / TESTOSTERONA»: pequeña a 68 px (×1,72), borde izquierdo común, −3 px.
  - 38 «haciendo en el / entrenamiento.»: 84/145 px (×1,73), remate centrado (x 97–983), el punto cuelga fuera de la caja, −3 px.
  - 14, 27, 29, 30, 33 y 44: líneas simples subidas de 72–79 px a 80 px.
  - 43 «balance»: pasa a blanco; el ámbar queda solo en «LA CLAVE».
  - Datos repetidos (§7, comprobación 14), capas apagadas, no borradas:
    - tarjeta «GFX · 01 horas sueño» (luna + «7 horas»);
    - etiqueta «6 h» de la batería (la batería se queda).
- **Revisado y ya cumple:**
  - nada bajo y = 1700;
  - márgenes ≥ 95 px;
  - un solo peso (Medium);
  - sin comas finales;
  - preguntas con ¿ ?;
  - todo el texto a la altura del pecho, y = 1035–1120.
- **Sin cambiar** (lo decide el editor): las líneas simples largas (5–6 palabras) no se partieron en bloques de 2–4 palabras.
- Hoja: `control_v1/056_v2_s5_sheet.png`. Proyecto guardado, sin exportar.

### Horizonte de pasos rodando (corrección del editor) · 04 · MOTION (2026-12-07, hoja s6)
- Cambio en la plantilla `04_PLANTILLAS/AE/scripts/gf_horizonte_lib.jsx` (`PL_HORIZONTE_PASOS`); se aplica a todos los pasos (`rodando:false` para volver al pop).
- **Círculos:** entran RODANDO por el arco de izquierda a derecha hasta la cresta, en ≤0,6 s con ease-out del 85 %.
  - La x va por claves.
  - La y sigue el arco por expresión: `cy + (R − √(R² − (x − cx)²)) − 96`.
  - El giro también va por expresión, `(x − cx)/90` rad, y el icono PNG gira con él porque es su hijo.
  - Al cambiar de paso, el círculo sale rodando hacia la derecha acelerando (≤0,27 s ≈ 8 fotogramas). El último se funde al final.
  - Los tiempos se ajustan a la duración de cada paso (el paso 2 dura 0,68 s).
  - Sombra del círculo a distancia 0, para que no gire con la rueda.
- **Texto:** fundido de entrada y de salida, con un desenfoque gaussiano de 24 → 0 que se va.
- **Resplandor:**
  - fuera el «borde brillo» (la raya blanca difusa a lo largo del arco);
  - nuevo halo radial gris claro de 450 × 400 (≈2,5× el círculo), desplazado hacia arriba, desenfoque 80, opacidad 35 % que «respira» ±3;
  - el borde va fino al 45 % de lado a lado, y «borde cresta» y «borde cresta brillo» (con máscara elíptica calada) solo brillan cerca de la cresta.
- Rehecho con `horizonte_056.jsx` (`HORIZ_ROTO=true`, roto delante) y después `camara_056.jsx`. Las capas TRANS vuelven a 2D.
- Hoja: `control_v1/056_v2_s6_horizonte_sheet.png`. Proyecto guardado, sin exportar.

### B-roll de películas montado (prueba aprobada por el editor) · 04 · MOTION (2026-12-07, hoja s7)
- Script `scripts/broll_montaje_056.jsx`.
  - Cada clip va dentro de su comp «BROLL · NN · …», interpretado a 23,976, escalado solo lo justo para llenar el alto, recortado en su «Centro X» y sin audio.
  - En `056_MAIN` va encima de la toma y debajo de gráficos y subtítulos.

| | Clip | Tramo del clip | Tiempo en el reel | Escala | Entrada | Salida |
|---|---|---|---|---|---|---|
| 01 | *Heat* | 7,25–8,75 s | 7,30–8,80 | 240 % | negativo + GF «Glitch rectángulos» (Diferencia) | GF Flash + obturador −15 dB |
| 02 | *Interstellar* | 10,70–12,70 s | 17,47–19,47 | 178 % | negativo corto + GF «Glitch destellos» (Exclusión) | negativo |
| 03 | *American Psycho* | 34,50–36,10 s | 34,97–36,57 | 178 % | GF Flash + negativo corto | GF «Glitch rectángulos» + negativo corto |

- **Transiciones del plugin GF:** se reproducen con sus propios recursos, igual que lo hace el panel en `host.jsx`.
  - «Glitch rectángulos» y «Glitch destellos» son las comps de `Glitch.aep`, centradas en el corte, con su sonido a −15 dB.
  - El Flash es un sólido 0→100→0 en 2+2 fotogramas con el Shutter 02 a −15 dB.
  - El «negativo» es una capa de ajuste con Invertir alternado fotograma a fotograma y un salto horizontal.
- **Sin montar la 04 (*Fight Club*):** cae dentro de la ventana del cortisol con Gabriel en roto delante (27,4–33,6 s), y su recorte quedaría flotando sobre la película.
- **Calidad:** *Heat* (1920×800) al 240 % se ve blando y oscuro; *Interstellar* al 178 % algo blando; *American Psycho* bien.
- La batería (gráfico, 33,6–36,57) queda encima de la frente de Bale.
- Proyecto guardado, sin exportar.

### Rotos con el mismo brillo que la toma · 04 · MOTION (2026-12-07, hoja s8)
- **Corrección del editor:** Gabriel se oscurecía al entrar la ventana del cortisol (27,4 s) y la cadena (39,87 s).
  - Causa: las 4 capas «ROTO · persona» (04 cortisol, 06 cadena, 07 horizonte, 51 LA CLAVE) aún tenían activas «GF · Toma · altas luces / niveles / viñeta». Esas correcciones eran del material HDR; la toma A ya las tiene apagadas y el material es SDR.
  - Se apagaron las tres en los 4 rotos.
  - Comprobado: con el roto encendido y apagado en el mismo instante, el cuadro es idéntico salvo donde el recorte tapa un gráfico.
  - Los rotos van por encima de sus ventanas glass, en modo Normal y sin efectos.
- **«Rectángulo vacío» en la ventana del cortisol:** era el contorno en el visor del null «GFX · 04 ventana cortisol · control» (385, 560), que no sale en el render.
  - Se apagó; sigue siendo padre, y el render queda idéntico píxel a píxel.
  - Los demás nulls de control de gráficos siguen igual y también se ven como cuadrado en el visor.
- Hoja `control_v1/056_v2_s8_roto_sheet.png`: frames 0,1 s antes y después de cada entrada y salida de roto.

### B-roll de ClipCafe apagado · 04 · MOTION (2026-12-07)
- El editor no quiere los clips de ClipCafe (*Heat*, *Interstellar*, *American Psycho*). En `056_MAIN` quedan apagadas, sin borrar y con un comentario, sus 15 capas: los 3 «BROLL · 0N», las «TRANS · BROLL» y las «SFX · BROLL», con el audio también apagado.
- Siguen listos los huecos (7,30–8,80 · 17,47–19,47 · 34,97–36,57) y sus transiciones. Cuando lleguen los clips verticales de Pinterest:
  - cambiar `clip`, `desde` y `cx` en `scripts/broll_montaje_056.jsx` y volver a correrlo;
  - después volver a encender las capas.

### Barrido de luz de las tarjetas glass que cruza entero · 04 · MOTION (2026-12-07, hoja s9)
- **Corrección del editor:** el CC Light Sweep («GF · barrido de luz») se quedaba parado a un lado de la tarjeta.
  - Causa: el Center iba de ∓480. Con la inclinación de −25° y el ancho de la franja, empezaba y terminaba dentro del borde.
- Script `scripts/barrido_glass_056.jsx` (se puede repetir), aplicado a la barra de café, la baldosa de café y la ventana del cortisol:
  - **Recorrido:** el Center va de fuera a fuera. Margen = ½ ancho + ½ alto · tan(25°) + 2 × ancho de la franja + 40 px: ∓568, ∓272 y ∓579.
  - **Curva:** cruce en 0,5 s, velocidad 0 → rápido → 0 con influencia 80 %. Empieza 0,25 s después de entrar la tarjeta.
  - **Segunda pasada** solo si la tarjeta dura más de 5 s (barra 17,02 s, cortisol 30,81 s). El salto de vuelta va en hold, fuera de la tarjeta.
  - **Recorte:** el sweep va en la propia capa «vidrio» (rectángulo redondeado), así que solo ilumina su alfa y no se sale de las esquinas.

### Batería del «6 horas» y taza en caja · 04 · MOTION (2026-12-07, hoja s10)
- **Bloque «6 horas»:** lo rediagramó el editor y es la versión buena. `cifra_6horas_056.jsx` queda bloqueado como obsoleto.
- **Batería:** el editor la arrastró y solo cambió un key de posición del null «GFX · 05 bateria recuperacion · control» (34,77 s → 688,8 / 1435,4), así que la batería viajaba de arriba abajo.
  - Se quitó ese key y todos los demás se desplazaron con el mismo delta (+388,8 / +865,4).
  - Ahora entra subiendo 40 px y creciendo de 85 a 100 %, se queda quieta en el sitio del editor (688,8 / 1435,4) y sale bajando 30 px. Ease 80 %.
  - La luna va emparentada al mismo null y sin keys de posición, así que queda en su sitio sin tocarla.
- **Taza en caja** con «alrededor de / 300 – 400», script `scripts/taza_en_caja_056.jsx`:
  - Baldosa de 85 px (null al 47,1 %), con su borde izquierdo en el del «300» (x 189), de y 926 a 1011, a 11 px del «300».
  - «alrededor de» al 96,3 %, ocupando x 290–890: el bloque queda en caja cerrada.
  - El null de la baldosa queda sin el key suelto de 12,33 s.
- **Regla para lo que se anime a partir de ahora:** la entrada va en un null padre o en el efecto Transformar, y la Posición de la capa visible no lleva keys.
- Hoja `control_v1/056_v2_s10_6horas_taza_sheet.png`.

### Bloque 29 «tengas buena recuperación.» alrededor de la batería · 04 · MOTION (2026-12-07, hoja s11)
- **Pedido del editor:** al irse el «6 horas», la batería y la luna se quedaban solas y el texto flotaba arriba en una sola línea de 916 px.
- Script `scripts/recuperacion_bateria_056.jsx`, que solo se corre una vez porque parte la capa por sus marcadores GF.
  - La caja tiene el ancho del gráfico: del borde izquierdo del cristal de la batería (x 489) al borde derecho de la luna (x 917).
  - «tengas buena» va a 54 px arriba, pegada a −3 px de la línea de abajo.
  - «recuperación» va a 80 px con el ancho exacto de la caja. El «.» cuelga fuera, 17 px.
  - El bloque ocupa y 1160–1281, con 12 px de aire hasta la luna. La batería y la luna no se tocaron.
- **Nota:** la jerarquía queda en ×1,48 y no en ×1,7 porque «tengas buena» no baja de 54 px. Con un hueco tan estrecho, «recuperación» queda por debajo de la base de 90 px.

### Batería y luna entran con el 6 · tamaño de «tengas buena recuperación.» · 04 · MOTION (2026-12-07, hoja s12)
- **Decisión del editor:** la batería y la luna entran a la vez que el 6 (34,267 s), no desde «que» (33,60 s).
  - Los in de todas las capas del grupo y los keys de entrada del null (posición, escala y slider de Opacidad) se retrasaron +0,667 s.
  - La baldosa de la luna crece con el mismo tiempo y la misma curva que el null (34,267 → 34,600, ease 80 %).
  - Las posiciones de reposo son las del editor, sin cambios. Las capas no tienen keys de posición: la animación va en el null.
- **Bloque 29:** con 54 px, «tengas buena» se leía pequeña.
  - Pasa a 64 px y «recuperación» a 96 px (×1,5).
  - La caja crece hacia la izquierda a x 404–917 y el borde derecho sigue alineado con la luna. El bloque ocupa y 1136–1281, con 12 px de aire hasta la luna.
- Hoja `control_v1/056_v2_s12_6horas_entrada_sheet.png` (33,6–36,6 s).

### Horizonte de pasos como en la ref. 005 · 04 · MOTION (2026-12-07, hoja s13)
- **Corrección del editor:** «cuánto» iba arriba del círculo y «entrenas» abajo, y no había contraste.
- **Librería** `04_PLANTILLAS/AE/scripts/gf_horizonte_lib.jsx`, ahora por defecto:
  - el círculo va centrado en el arco y el texto en 2 líneas debajo (64 px, 95 %);
  - encima del arco, una veladura oscura (negro al 70 %, más fuerte arriba);
  - debajo, una veladura gris medio al 55 % que se apaga hacia abajo;
  - el borde del arco va al 70 %.
- **En el 056** se rehízo con `scripts/horizonte_056.jsx` (HORIZ_ROTO = true): quitado `textoPartido` y `veloOpacidad: 75`, 18 capas, y el roto de Gabriel delante sin correcciones de color.
- **Ojo:** el subtítulo normal sigue saliendo a la vez («cuánto», «de energía mental»…) por debajo del horizonte y repite palabras. Queda para que el editor decida.
- Hoja `control_v1/056_v2_s13_horizonte_ref005_sheet.png`: una entrada (52,5 y 52,75) y un reposo por paso (53,6 · 56,3 · 57,9 · 59,6).

### s14 · «duerma» antes del contador + horizonte sin subtítulos debajo (2026-12-07, pedido del Director)
- **«6 horas»:** la capa «SUB · 28 V1 · que aunque duerma 2» entra ahora en 33,933 (la palabra «duerma» se oye en 33,94); sus curvas GF se adelantaron lo mismo, +0,333 s antes.
  - El out vuelve a 34,967, igual que el resto del bloque: al mover el in se había corrido a 34,13.
  - Orden en pantalla: que aunque → duerma (33,98) → contador 1…6 (34,26) → horas (34,48).
- **Horizonte:** el texto bajo el círculo **es** el subtítulo.
  - SUB 45–50 desactivados, con un comentario en cada capa.
  - SUB 44 recortado a 52,4. SUB 50 es un bloque del editor y se desactivó por orden del Director.
  - Texto del horizonte a 70 px (`tamTexto: 70` en `scripts/horizonte_056.jsx`; la librería sigue con 64 por defecto).
- Hoja `control_v1/056_v2_s14_duerma_horizonte_sheet.png` (33,7–34,9 y 52,3–59,6). Proyecto guardado, sin exportar.

## Pendiente al cerrar el 056 (decidido por el editor el 2026-12-07)
- El Director limpia el aprendizaje:
  - `00_SISTEMA/REGLAS_VIGENTES.md`, por rol, sin las reglas anuladas;
  - las reglas viejas pasan a un historial;
  - lista de comprobación obligatoria que cada agente marca antes de entregar;
  - actualizar agentes, skills y artifact para que apunten ahí.

### s15 · Taza del editor restaurada (2026-12-07, URGENTE del Director)
- `taza_en_caja_056.jsx` había reencajado la baldosa que el editor colocó a mano. Queda OBSOLETO, con un return al principio para que no se vuelva a ejecutar.
- `scripts/taza_restaurar_editor_056.jsx` devuelve los valores del editor:
  - null de reposo en 281,17 / 961,43 con escala 100: leídos del proyecto a las 20:32, antes del script, y confirmados midiendo su captura (la baldosa ≈174 px, borde izquierdo con el «300», base detrás de la parte de arriba del «300»);
  - «alrededor de» a 632,44 / 1009,04, escala 80.
- Animación: todos los keys de posición se desplazan juntos.
  - Entra en 11,067 → 11,4, subiendo 40 px y creciendo de 85 a 100 %.
  - Sale en 13,067 → 13,3, bajando 30 px y encogiendo a 92 %.
  - Ease 0/80 y sin viaje de arriba abajo.
- Taza: se recargó la `18_cafe_taza_icono_alfa.png` nueva de las 15:37 (fondo verde quitado, sin partes blancas).
- Hoja `control_v1/056_v2_s15_taza_editor_restaurada_sheet.png`: captura del editor | antes | después, más entrada y salida.
  - Los frames sueltos están en `control_v1/taza/`.
  - El autoguardado de las 14:19 no sirve porque es anterior a la baldosa.

### s14b · Horizonte, 2.ª corrección del editor (2026-12-07)
- Librería `gf_horizonte_lib.jsx`:
  - sin veladura oscura (solo si se pasa `veloOscuro > 0`);
  - veladura clara gris 0,62 al 60 %, con una máscara igual al arco desplazado 150 px y calado 300: sigue el arco y está a 0 % unos 300 px por debajo;
  - halo por paso hijo del círculo (setParentWithJump, Ø300, desenfoque 45, 25 %); se quitó el halo fijo de la cresta;
  - iconos a 60 % de Ø180 usando la parte visible del PNG (`frac`: pesa 0,877, cerebro 0,945, rayo 0,611, luna 0,673).
- `horizonte_056.jsx` rehecho (HORIZ_ROTO = true): 20 capas más el roto.
- Hoja `control_v1/056_v2_s14_duerma_horizonte_sheet.png`: «duerma» 33,98 / 34,35 / 34,65, entrada rodando 52,7 / 52,85 / 53,0, reposos 53,8 / 56,3 / 57,9 / 59,6 y la luna rodando en 59,05. Guardado, sin exportar.

- 2026-12-07 · El editor aprobó la taza restaurada (s15), «duerma» y el horizonte 2.ª versión (s14) tal como están, con el degradado y el halo sutiles.

### s16 · B-roll Pinterest (2026-12-07, aprobado por el editor)
- Script `scripts/broll_pinterest_056.jsx` (variable BRP). Monta una inserción igual que los huecos que ya existen:
  - precomp 1080×1920 con el clip al 150 %, sin audio, Unsharp 40 / 1,4 y contraste +6, sin velos;
  - capa 3D justo encima de la toma; los subtítulos van encima;
  - «corte en negativo» copiado de TRANS · BROLL 02: entra 1 fotograma antes y sale de −0,133 a +0,2 s.
- **Manchester by the Sea** (`BROLL · 04 · periodo agotado`): comp 22,767–24,433 (1,67 s), en «Ya después viene ese periodo», toma 23,62–25,30. Clip 0,50–2,17.
  - Sin gráficos en ese tramo.
  - Hoja `control_v1/056_v2_s16_broll_manchester_sheet.png`; frames en `control_v1/broll/`.
- **Spider-Man 2** (`BROLL · 05 · noche agotado`, s17): el editor eligió la opción (a). Va en comp 32,0–33,4 (1,4 s), sobre «que es lo que te permite». Clip 8,0–9,4.
  - Termina en 33,4 y no en 33,5 porque el negativo de salida dura +0,2 s: así acaba en 33,600, justo cuando entra «que aunque» (SUB 28, 33,600), sin pisarlo.
  - Ventana del cortisol: sus keys de salida se adelantaron 1,6 s (control: posición, escala y Opacidad, 31,767 → 32,0; gráfica v2: opacidad 31,85 → 32,0). Las 18 capas del bloque 04, roto incluido, cierran en 32,0. El remate de la curva (30,3–30,8) y la 2.ª pasada del brillo (31,31) quedan completos.
  - Hoja `control_v1/056_v2_s17_broll_spiderman_sheet.png` (31,5–33,8).
- **s17b · bloque 26 «arruinas tu / rutina / nocturna»** (revisión del Director). En reposo «rutina nocturna» quedaba en UNA línea a 132 px, casi montada, y durante la entrada «nocturna» se veía escalonada abajo.
  - `scripts/rutina_nocturna_056.jsx` (correr una sola vez) parte la capa por sus marcadores GF.
  - «rutina» se queda en su sitio (base 1168, x 117). «nocturna» va en su propia línea a 132 px: base 1260, 8 px de aire bajo la base de «rutina» y el mismo borde izquierdo.
  - Cada palabra conserva su entrada GF.
  - Hoja `control_v1/056_v2_s17b_rutina_nocturna_sheet.png` (31,3 / 31,6 / 31,9 / 31,867).
- **s17c · etiqueta «noche» de la ventana del cortisol** (Director): alineada al margen interior derecho, a 71 px del borde (x 634 de la comp), igual que «mañana» a la izquierda (x 136). La capa `GFX · 04 grafica · noche` pasa de x 350 a 332,5 (local).
  - El borde de la tarjeta (x 65–705) nunca la cortaba: la tapa la CABEZA de Gabriel (`ROTO · persona · 04 cortisol`, delante de la tarjeta) en 28,6 / 29,4 / 30,2 / 31,5. Solo se lee entera en 30,9.
  - Decisión del Director (opción c): se deja así. Que la cabeza tape parte de la tarjeta ES el efecto de profundidad del roto; no se sube «noche» por encima del roto.
  - Hoja `control_v1/056_v2_s17c_noche_margen_sheet.png` (recorte de la tarjeta en 28,6 / 29,4 / 30,2 / 30,9 / 31,5).

### s18 · Auditoría de la pasada completa v2 (2026-12-07, solo lectura: NO se arregló nada)
Pedido del Director después de que el editor aprobara la pasada completa. Sin export.
- **Hojas** (tiempo de comp en cada frame; frames sueltos en `control_v1/full/`):
  - `control_v1/056_v2_full_01.png`: 0,7–13,8 (bloques 01–11, taza, cafeína, entrada de la barra de café)
  - `control_v1/056_v2_full_02.png`: 14,4–27,0 (bloques 11–22, tachado, B-roll Manchester)
  - `control_v1/056_v2_full_03.png`: 27,9–38,0 (cortisol, B-roll Spider-Man, «6 horas», batería)
  - `control_v1/056_v2_full_04.png`: 40,4–49,8 (cadena dormir→testo→entreno, bloques 32–42)
  - `control_v1/056_v2_full_05.png`: 51,0–60,5 (balance, horizonte, LA CLAVE)
  - `control_v1/full/056_v2_full_extra_sheet.png`: detalles a 13,1 / 27,6 / 31,8 / 52,3
- **Datos:** inventario de capas en `control_v1/auditoria/inventario.tsv` (`scripts/auditoria_056.jsx`).
- **Lo que vale para todo el reel:**
  - SUB: todo 3D, Posición sin keys, una sola fuente (HelveticaNeue-Medium), ámbar una sola vez (LA CLAVE).
  - Ningún bloque termina en coma.
  - Roto: 4 (04 cortisol, 06 cadena, 07 horizonte, 51 LA CLAVE). Tienen los mismos efectos que la toma, «GF · Toma …» apagados en los dos, así que el brillo es el mismo.

| Bloque / pieza | Estado |
|---|---|
| 01 Hey Gabriel | OK |
| 02 ¿cuántas HORAS…? | aprobado por el editor |
| 03–04 Yo duermo unas / 7 horas promedio | OK (cifra ×5,5) |
| GFX 01 horas sueño | **resto:** el null `control` está activo y todos sus hijos apagados. No se ve nada; es una capa huérfana. |
| 05 ¿Y cómo haces para | OK |
| 06 trabajar, entrenar? | OK (la coma va dentro del bloque, no al final) |
| 07/08 ¿Cuántos cafés tomas / al día? | aprobado por el editor |
| 09 Yo me tomo | OK |
| 10 alrededor de / 300–400 / mg de cafeína + taza | aprobado por el editor (taza restaurada en s15) |
| GFX 10 icono-punto cafeína | **menor:** la línea nace en x −20 (sale por el borde izq., por debajo del margen de 60 px). |
| 11–13 entre las 8 / y las 2 de la tarde | aprobado por el editor |
| GFX 03 barra «Mi ventana de café» | **1)** «8 AM» y «2 PM» tienen 2 keys de Posición. **2)** Las etiquetas de la tarjeta son muy pequeñas (8 AM / 2 PM / 10 PM ≈ 20–25 px) y no se leen en el móvil. **3)** La tarjeta tapa el brazo y la mano de Gabriel (13,8–18,8). |
| 14 Después de las 2 de la tarde | **repetición:** viene justo después de «y las 2 de la tarde.» (bloque 13), con la barra mostrando 2 PM, y el bloque 18 repite «después de las 2?». Es lo que dice Gabriel, pero en pantalla se lee 3 veces. |
| 15/16 yo evito / la cafeína a toda costa | aprobado por el editor. **Aviso:** en 18,8 «la cafeína» toca el borde superior de la tarjeta de café (choque texto-gráfico). |
| 17–18 ¿Y por qué la evitas / después de las 2? | OK (18: ver repetición en 14) |
| B-roll 04 Manchester (22,77–24,43) | OK: corte en negativo, subtítulos encima, sin velos |
| 19–22 | OK |
| 23/24 mantener tu cortisol / bajo control. | aprobado por el editor |
| GFX 04 ventana cortisol | **1)** Margen: con la cámara, el borde izq. de la tarjeta queda a ≈20 px (27,6) y ≈30 px (31,8) del borde de pantalla, por debajo de 60. **2)** «04 grafica · punto» tiene 2 keys de Posición. **3)** «noche» queda tapada por la cabeza: es la decisión (c), se deja. |
| 25 Si no | OK |
| 26 arruinas tu / rutina / nocturna | OK (s17b) |
| B-roll 05 Spider-Man (32,0–33,4) + 27 que es lo que te permite | OK. El clip es más oscuro y cálido que la toma, pero se lee. |
| 28 «6 horas» + batería + luna | aprobado por el editor (no se toca) |
| 29 tengas buena / recuperación. | aviso: «tengas buena» a 64 px, por debajo de la escala pequeña de 80–90 |
| 30–31 | OK |
| 32–34 | OK |
| 35 fabrica la / TESTOSTERONA | aviso: «fabrica la» a 68 px (< 80) |
| GFX 06 cadena dormir→testo→entreno | **1) repetición:** las etiquetas repiten el subtítulo («Testosterona» con TESTOSTERONA en 43,3; «Entrenamiento» con «entrenamiento.» en 45,97). **2)** La etiqueta «Entrenamiento» queda tapada por la cabeza (roto) en 45,97 y se lee «En…nto». **3)** Los iconos y las etiquetas son muy pequeños (etiquetas ≈25 px) y están lejos del texto. **4)** El icono «Dormir» toca el margen izq. (≈60 px). |
| 36–38 | OK (entrenamiento ×1,7) |
| 39–42 | OK |
| 43 Tiene que haber un / balance | aviso: «balance» 245 / 82 = ×3,0, apenas por encima del techo de ×2,9 |
| 44 entre cuánto tú entrenas | **cortado + repetición:** el bloque acaba en 52,4 cuando entra el horizonte. A 52,3 solo se ve «entre cuánto»; «tú entrenas» nunca llega a aparecer, y el paso 1 del horizonte vuelve a escribir «cuánto entrenas». |
| GFX 07 horizonte | aprobado por el editor. Solo dato: sus iconos tienen 2–4 keys de Posición con influencia 12 (y LINEAL en el paso 1). Viene de la librería. |
| 51 ahí está / LA CLAVE | aviso: la cabeza (roto) tapa el centro de «CLAVE» (se lee «LA CL·AVE») |
| B-roll global | **observación:** solo hay 2 inserciones activas (22,8 y 32,0). No hay B-roll en 0–22,7 ni en 33,4–60,8, unos 27 s seguidos. Las 01 HEAT, 02 INTERSTELLAR y 03 AMERICAN-PSYCHO siguen apagadas. |

### s19 · Arreglos de la auditoría (Director, 2026-12-07). Guardado, sin export.
- **1 · Bloque 44 y horizonte** (`scripts/horizonte_desde_entre_056.jsx` + `horizonte_roto_inicio_056.jsx`):
  - SUB 44 apagado. El horizonte empieza en 51,533: keys de entrada de la base −0,867 s; el paso 1 entra en «entre» (keys −1,107 s) con el texto «entre cuánto / tú entrenas». Los pasos 2–4 y las salidas no cambian.
  - Roto del tramo nuevo: mate RVM nuevo `ROTO/TOMA-1_C0_3136-3194_mate.mov` y par «ROTO · persona/mate · 07 horizonte (inicio)» de 51,533 a 52,4.
  - Hoja `control_v1/056_v2_s19_horizonte_sheet.png`.
- **2 · Cadena 06** (`scripts/cadena_junto_texto_056.jsx`), aprobada por el Director:
  - Null ×1,9 en x 540, nodos a y≈1300, debajo del subtítulo (encima caía sobre la cara). Nodos ≈175 px, iconos ≈148 px.
  - Etiquetas «Testosterona» y «Entrenamiento» apagadas; «Dormir» se queda, a 42 px. Roto 06 apagado: la cadena va delante.
  - No salta: la cámara hace un acercamiento suave (42,6–43,0) y un alejamiento (44,6–45,0); el 3.er nodo entra en 45,47.
  - Hoja `control_v1/056_v2_s19_cadena_sheet.png`.
- **3–4 · Cortisol y barra de café** (`scripts/cortisol_cafe_ajustes_056.jsx`):
  - Cortisol: los dos nulls +50 px. Borde izquierdo en pantalla, con la cámara, de 64 a 161 px (antes 10). Los keys de «punto» pasan al efecto Transformar.
  - Barra: 8 AM / 2 PM / 10 PM a 40 px; el título «Mi ventana de café» también a 40 (si no, quedaba más pequeño que las etiquetas). Los keys de 8 AM y 2 PM pasan a Transformar. La tarjeta baja 42 px: borde superior en 1291, 25 px bajo «la cafeína» (1266) en 18,8.
  - Hoja `control_v1/056_v2_s19_cafe_cortisol_sheet.png`.
- **5–6 · Menores** (`scripts/menores_s19_056.jsx`):
  - «¿Y por qué la evitas?» y «¿después de las 2?» (cada bloque con su par).
  - «tengas buena» y «fabrica la» a 80 px; «balance» a 238 px (×2,9).
  - La línea del icono-punto de la cafeína empieza en x 118 de la comp: 63 px en pantalla.
  - Null «GFX 01 horas sueño · control» apagado. LA CLAVE sube de y 560 a 490: «CLAVE» se lee entera por encima de la cabeza.
  - Hoja `control_v1/056_v2_s19_menores_sheet.png`.
  - **Aviso de jerarquía:** con 80 px, TESTOSTERONA (117) queda ×1,46 y «recuperación.» (96) ×1,2, por debajo de ×1,7.
- **7 · B-roll propio P1–P4** (`scripts/broll_pinterest_056.jsx`, que ahora acepta `dir`/`fps`): BROLL 06–09, pantalla completa, sin audio, negativo GF al entrar y al salir, enfoque 15, contraste +6, sin velos.
  - P1 cafés Juan Valdez: 6,6–8,6, clip 0,5.
  - P2 reloj: **20,1–21,9** (no 19,2–21,0), clip 0,0. La barra del café sigue en pantalla hasta 20,07 y habría quedado encima del B-roll. Sale en 22,1, antes de Manchester (22,73).
  - P3 gym 4K a 50 fps, nativo sin fusión de fotogramas: **37,267–39,3** (no 37,0). La batería sigue hasta 37,23. Clip 1,0.
  - P4 autocuidado: 47,3–49,6, clip 4,0.
  - P1 y P2 son de iPhone (≈29,98 fps variable) y se interpretan a 29,97.
  - Hoja `control_v1/056_v2_s19_broll_propio_sheet.png`.

## s20 · Texto diagramado con el B-roll propio (editor vía Director, 2026-12-07)
Pedido: en cada inserción el texto se diagrama con el plano, con la palabra clave detrás del sujeto (roto) cuando ayuda.
Scripts nuevos:
- `scripts/broll_diagrama_056.jsx`: reparte las líneas por inserción. Las capas nuevas «SUB · NN BROLL · …» se duplican del SUB original (mismo motor GF, sin su máscara) y llevan un marcador por palabra.
- `scripts/broll_roto_056.jsx`: precomp «ROTO · BROLL NN» (mismo clip y mismos efectos, mate RVM de luma) encima de la palabra clave.

Ambos se pueden repetir; los cortes de los SUB originales quedan anotados en el comentario de cada capa.

| Inserción | Texto | Roto |
|---|---|---|
| P1 cafés (6,867–9,167) | «¿Cuántos» 76 px arriba a la izquierda · **CAFÉS** 190 px sobre los vasos · «tomas al día?» 76 px alineado a la derecha | Mano, con `ROTO/BROLL06_P1_12-78_mate.mov`. Los vasos no salen en el mate (RVM solo recorta personas), así que CAFÉS va delante de los vasos y no llega a la mano. |
| P2 reloj (20,667–21,9) | «¿después de las» 80 px · **2?** 360 px en diagonal sobre el reloj | **Sin roto**: el mate salió gris y sucio, con el fondo incluido. ⚠️ El editor rechazó el plano después (muñeca de mujer) y el archivo está en `_rechazados`. Falta montar el recambio (P2B/C/D, ver `OPCIONES_PROPIO.md`) y rehacer este texto. |
| P3 gym (37,5–39,867) | «buena» 64 px · **RECUPERACIÓN?** 118 px a y 360–472, detrás de la cabeza cuando Gabriel sube (38,6–39,3) | Sí, con `ROTO/BROLL08_P3_46-156_mate.mov`; borde del pelo limpio. |
| P4 autocuidado (47,467–49,267) | «ya podría estar bien» 64 px · **DURMIENDO** 160 px, detrás de la cabeza · «bien?» 64 px a la derecha | Sí, con `ROTO/BROLL09_P4_116-192_mate.mov`; borde del pelo limpio. |

- **Salida:** P1 y P3 siguen con el texto diagramado hasta el final del bloque sobre el A-roll (no pisa la cara), para que la frase no se repita en su sitio de antes. P2 termina con el B-roll, porque ahí el «2?» caería sobre la cara.
- **Hojas:**
  - `control_v1/056_v2_s20_broll_diagrama_sheet.png` (entrada, reposo y salida).
  - `control_v1/056_v2_s20_broll_bordes_sheet.png`.
  - Frames sueltos en `control_v1/s20/`.

## s21 · Franja #FDD400 de la ref. 059 (editor vía Director, 2026-12-07)
Script `scripts/franja_056.jsx` (se puede repetir).

Cada franja es una capa de forma «FRANJA · …»:
- rectángulo de esquinas rectas, color #FDD400;
- emparentada a su línea de texto, así que va montada en su animación y en la cámara, sin keys de Posición;
- aparece de golpe, con su ancho final, en el primer marcador;
- va debajo de todas las líneas del bloque.

El texto de dentro pasa a negro, sin sombra ni resplandor. Para que las palabras suban dentro de la franja sin que esta se mueva ni se estire, cada texto lleva como mate alfa una copia de la franja («… · mate», apagada).

| Bloque | Franja | Notas |
|---|---|---|
| 02 «¿cuántas / HORAS / duermes al día?» (bloque del editor; no se movió nada) | 757×176 px desde 1,07 | Margen 12 px arriba y 8 px abajo, no 15: entre «¿cuántas» y «duermes» no hay más hueco. |
| 23/24 «mantener tu cortisol / bajo control.» (bloque del editor; no se movió nada) | 809×128 px desde 28,90 | Margen 6 px arriba. La mayúscula de «bajo control.» ya sube por encima de la línea base de «mantener tu cortisol», así que el borde superior de la franja queda bajo la parte baja de esa línea blanca. El mate deja pasar la «j». |
| 43 «Tiene que haber un / balance» | 840×201 px desde 51,17 | «balance» deja de ser ámbar: va en negro, a 238 px, y baja 34 px (y 1270) para dejar aire bajo «Tiene que haber un». |

- **Entrada:** el motor GF sube las letras durante ≈0,5 s y se ven cortadas por el borde inferior de la franja hasta que llegan, como un barrido hacia arriba.
- **Hoja:** `control_v1/056_v2_s21_franjas_sheet.png` (entrada, a media animación y en reposo).

## s22 · Ajustes del Director, glass claro y cortisol pro (2026-12-07)
- **P2 rechazado** (no es Gabriel):
  - quitada la diagramación de P2 y SUB 18 restaurado (20,667–22,767);
  - apagadas «BROLL · 07 …» y sus dos «TRANS · BROLL 07 …». No se borran hasta que llegue el recambio.
- **Jerarquía:**
  - **TESTOSTERONA:** 117 → 119 px (escala 132, x 553). Es el máximo: con el acercamiento de cámara (43,0) ya estaba a 53 px del borde, y así queda a 60 px de los dos lados. Ratio ×1,48 sobre «fabrica la», que se movió +13 x y −8 y para seguir alineada.
  - **«recuperación.»:** 96 → 136 px (×1,7).
    - El bloque «tengas buena / recuperación.» pasa a x 110 (borde izquierdo) y sube 30 px (líneas base 1152 / 1261), para que el punto no toque la baldosa de la luna.
    - Batería y luna sin tocar.
- **DURMIENDO (P4):** sube a la línea base 390 (letras de 273 a 393). Ahora la cabeza solo muerde el borde de abajo. «ya podría estar bien» va en 228 y «bien?» en 475.
- **Glass claro**, de prueba, solo en barra del café, cortisol y batería (`scripts/glass_claro_056.jsx`, con `revertir: true` vuelve atrás):
  - Vidrio: relleno blanco frío al 15 % (antes negro al 70 %), borde fino al 38 %, brillo de arriba al 9 %, sombra al 28 %.
  - Desenfoque 40 y «GF · cristal» (HLS: luminosidad +6, saturación +18).
  - Mancha de color al 45 %.
  - Sombra suave en los textos de dentro.
  - 8 AM / 2 PM en un ámbar más intenso para que se lean.
- **Cortisol pro** (`scripts/cortisol_pro_056.jsx`):
  - rejilla de 3 líneas finas al 16 %;
  - área en ámbar al 38 % que se desvanece hacia abajo;
  - «tarde» nueva y etiquetas alineadas con la curva (izquierda, centro y derecha);
  - halo de 64 px en el punto final.
- **Hoja de prueba:** `control_v1/056_v2_s22_glass_prueba_sheet.png` (VIEJO arriba, NUEVO abajo). Pendiente de que la apruebe el editor antes de pasarlo a las baldosas de iconos y a la cadena.
- **Hoja de jerarquía y DURMIENDO:** `control_v1/056_v2_s22_jerarquia_durmiendo_sheet.png`.

## s23 · Cola de cierre del Director (2026-12-07). Guardado tras cada paso; sin exportar
**Hecho**
1. **Franjas s21b** (`scripts/franja_056.jsx` reescrito):
   - El texto va centrado en la franja. La franja se mide sobre la tinta real en reposo: tope de la letra más alta −15 px; abajo, línea base +15 px, o fondo de la descendente +8 px si la hay (la «j»).
   - El mate es la franja exacta: en reposo no se corta nada; solo corta durante la entrada, mientras las letras suben desde dentro.
   - Solo se movió la Y de las líneas blancas vecinas. La Y original queda en el comentario `[franja_y0 …]`:

     | Bloque | Cambios de Y | Franja |
     |---|---|---|
     | HORAS | «¿cuántas» −24 (y 963)<br>«duermes al día?» +26 (y 1252) | 757×192 px |
     | bajo control. | «mantener tu cortisol» −24 (y 1076)<br>«bajo control.» +9 (y 1213) | 809×159 px, la «j» dentro |
     | balance | sin cambios (×2,9, y 1270) | 840×205 px, 16 px de aire bajo «Tiene que haber un» |

   - Hoja: `control_v1/056_v2_s21b_franjas_sheet.png` (reposo de las 3 + 2 frames de entrada).
2. **DURMIENDO legible:** a 48,4 s la cabeza tapaba «RM». Se subió el bloque P4:
   - «ya podría estar bien»: 228 → 205;
   - DURMIENDO: línea base 390 → 345;
   - «bien?»: 475 → 432.
   - Ahora la palabra se lee entera y la cabeza solo roza el borde de abajo. Las Y viejas quedan en `[dur_y0 …]`.
3. **P2 provisional = P2B** `P2B_reloj-volante-sol_IMG_8422.MOV`, del segundo 1,5 al 3,3, en 20,1–21,9:
   - Nueva precomp y capa «BROLL · 07 · reloj volante sol · PROPIO P2B»: copia de la de P2 con el mismo grade, sin audio.
   - Reactivadas las dos «TRANS · BROLL 07 … negativo».
   - La capa vieja de P2 (IMG_8444) sigue apagada y no se borra.
   - Texto rehecho sobre el cielo:
     - «¿después de las»: 80 px, x 90, y 380;
     - «2?»: 360 px, x 70, y 700;
     - sin roto.
   - SUB 18 entra entero en 21,9. **Pendiente de que lo confirme el editor.**
4. **Glass claro y cortisol:** no se hizo nada nuevo. Sigue solo la hoja de prueba vieja/nueva de s22. Solo están cambiados los 3 grupos de la prueba (barra del café, cortisol y batería); se revierten con `GLS.revertir: true`.

**No hecho / pendiente del editor**
- Aprobar el glass claro y el cortisol pro, y luego pasarlos a las baldosas de iconos y a la cadena.
- Confirmar P2B como recambio definitivo; después, borrar la capa y la precomp de P2 (IMG_8444).
- Revisar las franjas s21b y DURMIENDO en la hoja.
- Export: no se hizo (orden fija).

## Para cuando vuelva el editor (Director, 2026-12-07, antes de apagar)
Todo guardado en `056_SUENO-Y-CAFEINA_v2.aep`; no se exportó nada. Le toca decidir al editor:
1. **Glass claro y cortisol:** aprobar o ajustar la hoja `control_v1/056_v2_s22_glass_prueba_sheet.png` (arriba la versión vieja, abajo la nueva). Por ahora solo cambiaron la barra del café, el cortisol y la batería; con su OK se pasa a las baldosas y a la cadena, o se revierte.
2. **Reloj P2B** (IMG_8422, provisional, 20,1–21,9 s): confirmar, o elegir P2C o P2D. Lleva escudo Porsche.
3. **Franjas #FDD400** (s21b): revisar. Las líneas blancas de HORAS y «bajo control.» se separaron ±24 px.
4. Revisar las hojas s19–s22: B-roll propio diagramado con roto, jerarquía y DURMIENDO.

Después: motion blur al final, quitar el proxy, actualizar el enlace a Premiere, exportar con su OK y hacer la limpieza de REGLAS_VIGENTES.

## s24 · Correcciones del editor: rotos, salidas, franja con barrido, diagramación pegada y SFX (2026-12-09)
**After se colgó** a mitad de la franja (lo cerró el editor). Último guardado a las 01:18: tenía **los rotos** hechos; las franjas, las salidas, el aire y los SFX no. Se rehízo desde la franja, un paso cada vez, guardando después de cada uno. Las comprobaciones se renderizaron con la comp a resolución ½ y en tandas de 8 frames o menos; luego se devolvió a resolución completa.

**Estado del editor, respetado:** foto en `control_v1/s24/estado_editor.json`:
- DURMIENDO: y 429.
- «bien?»: 994, 490.
- «¿Cuántos»: 100, 1120.
- CAFÉS: 88, 1310, a 190 px.
- «tomas al día?»: 660, 1405.

No se movieron.

1. **Rotos** (`scripts/rotos_056.jsx`):
   - Se compararon los píxeles con cada roto encendido y apagado.
   - **Apagados** (enabled = false; no se borra nada del disco):
     - «ROTO · BROLL 06» (la mano de CAFÉS): CAFÉS va delante de los vasos.
     - «ROTO · persona · 51 V12 · LA CLAVE»: no cambiaba ni un píxel.
   - **Se quedan:**
     - cortisol;
     - BROLL 08 (RECUPERACIÓN; tapa poco, pero algo);
     - BROLL 09 (DURMIENDO detrás de la cabeza; alineado con su BROLL);
     - horizonte (inicio y entero).
2. **Franjas con barrido** (`scripts/franja_056.jsx`):
   - Entran dibujándose de izquierda a derecha en 0,25 s (ease 85 %) y salen barriendo hacia la derecha.
   - El mate copia las keys: las palabras negras aparecen detrás del barrido.
   - «balance» dura 0,37 s: su entrada y su salida se reparten el tramo (0,13 s cada una, con 0,1 s quieta).
   - Arreglado en el script: re-coger el rectángulo tras addProperty; sin dy, no mueve ninguna línea.
3. **Salidas** (`scripts/salidas_056.jsx`): función común por expresión, ligada al outPoint. GF no trae salida para texto.
   - Dura 0,25 s o ⅓ de la capa si es corta; ease-in cúbico.
   - Texto: fundido y sube 18 px. Gráficos: fundido, sube 10 px y escala a 97.
   - Se puso en **74 capas**.
   - Se saltaron:
     - las que ya tenían salida, porque los grupos glass ya se funden con su control;
     - los textos con franja (salen con el barrido);
     - los vídeos y los mates.
4. **Diagramación pegada** (`scripts/bloques_aire_056.jsx`): se midieron 21 bloques.
   - Apretado «¿después de las» contra «2?»: 41 → 11 px (y 380 → 410).
   - Los bloques con franja conservan el aire que pidió el Director.
   - Los del editor (CAFÉS, DURMIENDO) no se tocan.
   - El resto ya estaba pegado.
   - **Arreglado de paso:** SUB 18 «¿después de las 2?» acababa en 24,0 s, en vez de 22,767, y pisaba a «Ya después viene». Lo causó s23 (AE empuja el out al mover el in); repuesto y corregido en `broll_diagrama_056.jsx`.
5. **SFX del plugin en frases clave** (`scripts/sfx_claves_056.jsx`): con la función del plugin `GF.sonEnTiempos`, la misma del interruptor SFX, a −15 dB y debajo de su capa:

   | Tiempo | Frase | Sonido |
   |---|---|---|
   | 1,07 | HORAS (franja) | Freehub Pitch Steps |
   | 7,10 | CAFÉS | Positive 05 |
   | 11,07 y 11,50 | 300 – 400 | Small Plastic 04 (en 11,80 ya estaba el clic de «mg») |
   | 13,83 | 8 | Positive 05 |
   | 15,30 | 2 | Negative Notification 04 |
   | 28,90 | bajo control. (franja) | Freehub |
   | 34,27 | 6 | Negative Notification 04 |
   | 51,17 | balance (franja) | Freehub |
   | 60,30 | remate «LA CLAVE» | impacto, ya estaba |

   - También se quedan los SFX que estaban de antes: «7 horas» positivo (3,43) y «mg» clic (11,80).
   - Sin solapes entre SFX ni con los negativos de B-roll.
   - En el resto de bloques, el SFX está apagado.

**Hojas:**
- `control_v1/056_v2_s24_franjas_cafes_durmiendo_sheet.png`: entrada, reposo y salida de las 3 franjas, de CAFÉS y de DURMIENDO.
- `control_v1/056_v2_s24_salidas_sheet.png`: 6 salidas al azar.

**Pendiente:** que el editor revise las hojas y escuche los SFX. No se exportó.

## s25 · Paso a 1080, salidas antes del corte del B-roll y puntuación pequeña (2026-12-09)
After se volvió a cerrar solo. El Director decidió trabajar en **1080×1920**: en 4K se colgaba. El v2 no se toca. Ahora se trabaja en **`056_SUENO-Y-CAFEINA_v3_1080.aep`**.

1. **Paso a 1080** (`scripts/pasar_a_1080_056.jsx`, por pasos: listar, guardar, escalar, fuentes, tiempos):
   - No había ninguna comp de 2160×3840, porque 056_MAIN ya era 1080; «escalar» no cambió nada.
   - **fuentes**: 8 vídeos 4K cambiados por su versión 1080, con escala ×2 en cada capa que los usa:
     - la toma `NORMALIZADO/…TOMA-1_SDR709_1080.mov`, que sale de la SDR709 para conservar el color y el grade de los rotos;
     - P3;
     - 6 mates de roto.
     Los fps y la duración son idénticos.
   - **Aprendido:** al hacer `replace()` con otro tamaño, After YA reescala solo el ancla y los puntos de los efectos. Reescalarlos otra vez los deja a ¼; el primer intento salió así.
   - «Tonal Width» de Sombras/Iluminaciones es un porcentaje, no píxeles. Ese v3 se cerró sin guardar y se rehízo desde el v2.
   - Los radios en píxeles (Sombras/Iluminaciones y Máscara de enfoque) se dividieron por 2.
   - **Caché:** After servía fotogramas de cuando la toma estaba a medio convertir. Se arregló con `app.purge(ALL_CACHES)` y recargando la toma. Antes de comparar hay que vaciar la caché.
   - **Comparación** del v2 y el v3 a ½ y a ¼ (HORAS, CAFÉS, DURMIENDO, horizonte, cortisol, cadena, 2?, balance), con `scripts/comparar_v2_v3_056.py`:
     - desplazamiento ≤0,1 px y diferencia media ≤3,6/255;
     - todo OK, y el Director lo revisó;
     - «noche» en la tarjeta del cortisol es correcto: el v3 enseña la curva completa;
     - hoja: `control_v1/056_v3_1080_s25_comparacion_sheet.png`.
2. **Salidas antes del corte del B-roll:** el texto sobre B-roll acaba en el último frame del B-roll; su salida GF va ligada al final de la capa.
   - «¿Cuántos», «CAFÉS» y «tomas al día?»: 9,167 → **8,600**.
   - «buena» y «RECUPERACIÓN?»: 39,867 → **39,300**.
   - DURMIENDO y «2?» ya acababan dentro de su B-roll.
   - Los subtítulos de voz que cruzan el corte («ese periodo donde», «que es lo que te permite», «Sí, correcto.») se quedan, por decisión del Director.
   - Hoja: `control_v1/056_v3_1080_s25_salidas_corte_sheet.png`.
3. **Puntuación pequeña** (`scripts/puntuacion_pequena_056.jsx`, con characterRange): el signo va al tamaño del texto pequeño del bloque, en su línea base. La capa se recoloca para que las letras no se muevan.
   - «entrenamiento.» → 84.
   - «recuperación.» → 80.
   - «bajo control.» → 90; la franja y su mate se recortaron 12 px por la derecha.
   - «2?» → 80.
   - «RECUPERACIÓN?» → 64.
   - Hoja: `control_v1/056_v3_1080_s25_puntuacion_sheet.png`.

**Pendiente:**
- El editor está retocando «¿después de las / 2?» y «buena / RECUPERACIÓN?» a mano. Cuando avise que guardó, se leen sus valores como «respetar».
- Rehacer las diagramaciones que se perdieron con los cierres, comparándolas con `FORMATO_EJEMPLOS/BIEN_056_*`:
  - CAFÉS pegado y más grande;
  - DURMIENDO detrás de la cabeza con el roto de P4;
  - las franjas al estilo de la ref. 059.
- Revisar todos los rotos: mate _1080, alineado y uso real. Hacer una hoja de cada uno con el roto encendido y apagado.

No se exportó.

## s25b · Rediagramación con las referencias BIEN y revisión de rotos (2026-12-09)
El editor guardó sus retoques. Se marcaron como **suyos, no tocar**: «¿después / de las / 2?» (3 capas), «buena / RECUPERACIÓN?» y la capa nueva «GFX · 10 cafeina icono punto». Los valores están en `control_v1/s25_1080/estado_editor_s25.json`.

Script nuevo: `scripts/bloque_pegado_056.jsx`. Coloca las líneas pequeñas pegadas a la grande, midiendo la tinta: a «gap» px de la altura de las mayúsculas o de la línea base, y alineadas al borde izquierdo o derecho de la letra grande. No toca las capas del editor.
Hoja con la referencia al lado: `scripts/hoja_bien_056.py`.

1. **CAFÉS**: grande a 230 px; «¿Cuántos» pegado encima (10 px) y alineado a la C; «tomas al día?» pegado debajo (12 px) y alineado a la S. Hoja: `control_v1/056_v3_1080_s25_cafes_vs_BIEN.png`.
2. **DURMIENDO**: el bloque baja 36 px para que la cabeza (roto P4) tape más la parte baja de «RMI»; «ya podría estar bien» va pegado y alineado a la D, y «bien?» pegado a la derecha. Hoja: `…_durmiendo_vs_BIEN.png`.
3. **Franjas** (HORAS, bajo control., balance): el texto estaba unos 4–6 px bajo de centro. Ahora el rectángulo y su mate están centrados: 15 px arriba y abajo, y 8 px bajo la «j». Se cambiaron todas las keys, así que la entrada de izquierda a derecha y la salida se mantienen. Hoja: `…_franjas_sheet.png`.
4. **Repaso de «línea + cifra gigante»**: 7 horas, 300–400, 8, 2, 6 horas y TESTOSTERONA ya estaban bien. Se corrigió **«ahí está / LA CLAVE»**: «ahí está» estaba abajo, suelto; ahora va pegado encima, alineado a la L. Hojas: `…_repaso_cifras_sheet.png`, `…_la_clave_sheet.png`, `…_2_vs_BIEN.png`, `…_recuperacion_vs_BIEN.png`.
5. **Rotos**:
   - **Fallo encontrado:** los 5 mates de la toma (LA CLAVE, cadena, cortisol, horizonte y horizonte de inicio) cuelgan de «ROTO · persona · LA CLAVE» y quedaron desplazados **+270,+480 px** en el paso de fuentes (s25). Se corrigió la posición a 540,960; la original está en el comentario de cada capa.
   - El «noche» que salía en el cortisol del v3 era este fallo: en el v2 la cabeza lo tapaba.
   - Activos y en uso: cortisol (la cabeza tapa el final de la tarjeta), horizonte de inicio y horizonte (la cabeza tapa la línea del horizonte), BROLL 08 (base de RECUPERACIÓN) y BROLL 09 (DURMIENDO).
   - Apagados y fuera del render, porque no tapan nada: LA CLAVE, cadena y BROLL 06 (CAFÉS va delante, sin roto).
   - Hoja con encendido, apagado y en rojo lo que tapa: `control_v1/056_v3_1080_s25_rotos_on_off_sheet.png`.

**Para el editor:** con el roto del cortisol, la cabeza tapa entera la palabra «noche» a los 28 s. ¿Se deja así, como en el v2, o se mueve la tarjeta para que se lea?
No se exportó.

## s25c · Puntuación quitada, DURMIENDO subido y música de cama (2026-12-09)
1. **Puntuación que no aporta en palabras grandes** (`scripts/quitar_puntuacion_056.jsx`; el texto original queda en el comentario de cada capa):
   - «RECUPERACIÓN?» → «RECUPERACIÓN». Es el bloque del editor: las letras no se mueven (capa −14,5 px en X para mantener el borde izquierdo).
   - «recuperación.» → «recuperación».
   - «entrenamiento.» → «entrenamiento»; sigue enrasada a la derecha con «haciendo en el».
   - «bajo control.» → «bajo control»; la franja y su mate pasan de 796 a 777 de ancho, con el mismo aire.
   - Se quedan: «2?» (pequeño), y en texto pequeño «de la tarde.», «la cafeína a toda costa.», «tomas al día?», «bien?» y «duermes al día?».
2. **DURMIENDO**: en s25b la cabeza tapaba ~77 % de la altura de las letras. La línea base sube a 410 (tope de mayúsculas en 296). En 48,4 / 48,65 / 48,9 / 49,15 la cabeza llega a y ≈ 377, así que tapa ≈ 28 % (el tercio inferior) y la palabra se lee. Las líneas pequeñas se movieron con ella. Hojas: `control_v1/056_v3_1080_s25c_durmiendo_vs_BIEN.png` y `…_durmiendo_4frames_sheet.png`.
   - El roto del cortisol tapa «noche»: se queda así, por decisión del editor.
3. **Música**: «MUSICA · 01 Epic Classic Violin Solo» (`03_RECURSOS/MUSICA/…wav`, en 06_AUDIO/MUSICA) va en la capa más baja de 056_MAIN, desde 0.
   - Nivel −27 dB; fade in 0–0,5 s; fade out 53,5–55 s.
   - La canción tiene 1 s de silencio al principio y su **final musical cae en el segundo 53,5**: a los 55 ya es silencio.
   - **Mezcla de prueba** (`control_v1/056_v3_1080_s25c_mezcla_prueba.wav`, hecha con `scripts/mezcla_prueba_056.py`, porque la cola de AE se detiene con ERR_STOPPED):

     | Pista | LUFS | Pico |
     |---|---|---|
     | Voz sola | −21,2 | −0,9 dBFS |
     | Música sola | −39,6 (18,4 dB por debajo de la voz) | −26,8 dBFS |
     | Mezcla | −21,2 | −1,0 dBFS |

   - Con −17 dB la música medía −29,6 LUFS: solo 8 dB por debajo de la voz.

**Pendiente:**
- Decidir dónde empieza la música para que su final coincida con el remate.
- La voz mide −21 LUFS: para redes conviene llevar la mezcla a ≈ −14 LUFS en el export, con un limitador.
No se exportó el vídeo.

## s25d · Música alineada con LA CLAVE (2026-12-09)
El editor eligió que la música empiece en ≈6,5 s para que su final caiga con LA CLAVE.
- La capa empieza en **6,800 s**. La canción trae 1 s de silencio, así que suena desde 7,8 s, ya en CAFÉS, sin tocar el gancho.
- Su final musical (53,5 s del archivo) cae en **60,3 s**, con el impacto de LA CLAVE.
- Nivel −27 dB; fade in 7,80 → 8,55 s (0,75 s); fade out corto 60,5 → 60,83 s.
- Mezcla de prueba `control_v1/056_v3_1080_s25d_mezcla_prueba.wav`: −21,2 LUFS con pico −0,8 dBFS. La música sola mide −39,6 LUFS, 18,4 dB bajo la voz, y se apaga entre 60,0 y 60,5 s.
No se exportó el vídeo.

## s25e · Voz a −14 LUFS y música subida (2026-12-09)
- **Voz** (capa «A · TOMA-1 · tramo 1»): +7 dB a pelo clipeaba 52 de 608 tramos de 0,1 s. Se añadió el efecto «AUD · Voz · compresor +12 (−14 LUFS)» (Compressor de After): umbral −16 dB, 3:1, knee 6, ataque 6 ms, release 440 ms (auto off), makeup +12 dB y límite de salida −1 dB. El nivel de la capa sigue en 0.
- **Música**: −27 → **−20 dB**.
- **Mezcla de prueba** `control_v1/056_v3_1080_s25e_mezcla_prueba.wav`, simulada con ffmpeg con la misma cadena:

  | Pista | LUFS | Pico |
  |---|---|---|
  | Voz | −14,0 | −0,8 dBFS |
  | Música | −32,6 (18,6 dB por debajo) | — |
  | Mezcla | −14,0 | −0,4 dBFS |

  El pico de la mezcla pasa de −1 por los SFX y la música encima de la voz.
- **Pendiente:**
  - Limitador de pico verdadero a −1 dBTP en el export (Media Encoder), o bajar algo los SFX.
  - Los SFX siguen a −15 dB y ahora suenan 7 dB más bajos respecto a la voz.
  - El compresor de After no se pudo escuchar en un render de AE: la cola de solo audio da ERR_STOPPED. Comprobarlo al oído en la vista previa.
  - La voz limpia del editor (`056_VOZ_LIMPIA.wav`) está en espera: no se ha tocado.
No se exportó el vídeo.

## s25f · SFX a −9 dB y limitador en el export (2026-12-09)
- **SFX**: decisión del Director: pasan de −15 a **−9 dB**, para que suenen igual que antes respecto a la voz, que ahora va a −14 LUFS.
  - Mezcla de prueba `control_v1/056_v3_1080_s25f_mezcla_prueba.wav`: −13,9 LUFS con pico −0,1 dBFS.
  - Con el limitador del export simulado (`…_mezcla_prueba_limitada.wav`): −14,1 LUFS con pico −1,2 dBFS.
  - Aplicado en After después de cerrar el cuadro de diálogo (ya estaba cerrado): 14 capas «SFX · …» a −9 dB. Dos de ellas, «SFX · BROLL 01 salida GF flash» y «BROLL 03 entrada GF flash», tienen el audio apagado y no suenan. Guardado.
- **EXPORT (obligatorio)**: limitador de pico verdadero a **−1 dBTP** en el ajuste de export de Media Encoder (Efectos › Normalización de sonoridad / Limitador de picos). La mezcla no se baja.
No se exportó el vídeo.

## s25g · Voz limpia del editor (2026-12-09)
- `03_RECURSOS/AUDIO/056_VOZ_LIMPIA.wav` (limpiada con Adobe Podcast, −23,4 LUFS) está importada en 06_AUDIO y colocada en 056_MAIN como «VOZ · 056 limpia (Adobe Podcast)», desde el segundo 0, encima de la música.
- **Sincronía** con la voz original del montaje (correlación de envolvente en 0–20, 20–40 y 40–60 s): desfase ≤ 0,25 ms (0,01 frames), correlación de 0,94 / 0,84 / 0,82. OK.
- El audio de la toma está **silenciado sin borrar capas**: «A · TOMA-1 · tramo 1» tiene el audio apagado y los ROTO · persona ya lo tenían apagado. El compresor pasó de la toma a la voz nueva con los mismos ajustes: −16 dB, 3:1, knee 6, ataque 6 ms, release 440 ms, compensación +12 dB y límite −1 dB.
- **Mezcla de prueba** `control_v1/056_v3_1080_s25g_mezcla_prueba.wav`:

  | Pista | LUFS | Pico |
  |---|---|---|
  | Voz | −13,9 | −0,9 dBFS |
  | Música (−20 dB) | −32,6 (18,7 dB por debajo) | — |
  | Mezcla, SFX a −9 dB | −13,9 | −0,5 dBFS |
  | Con el limitador del export (`…_limitada.wav`) | −13,9 | −1,2 dBFS |

- Export: limitador de **−1 dBTP** obligatorio.
No se exportó el vídeo.

## s25h · Voz del entrevistador igualada a la de Gabriel (2026-12-09)
- **Corrección del editor:** el entrevistador sonaba mucho más fuerte que Gabriel. Se localizaron sus 5 intervenciones en la transcripción palabra a palabra: «¿cuántas horas duermes al día?», «¿Y cómo haces… ¿Cuántos cafés tomas al día?», «¿Y por qué la evitas después de las 2?», «¿Y de qué me sirve tener buena recuperación?» y «Entonces, ¿con eso ya podría estar bien, durmiendo bien?».
- En la capa «VOZ · 056 limpia» hay 19 keys de Niveles de audio, con rampas lineales de 2 frames hacia dentro del tramo. Entre cada rampa y la palabra de Gabriel más cercana quedan ≥ 0,1 s. El compresor se mantiene y su compensación pasa de +12 a **+14 dB**, para que todo el reel siga en −14 LUFS.

  | Tramo del entrevistador | Antes (s25g) | Bajada | Después |
  |---|---|---|---|
  | 0,00–2,45 «¿cuántas horas…?» | −11,6 LUFS (+4,1 LU) | −3,3 dB | −13,9 (0,0) |
  | 4,80–9,05 «¿cómo haces… cafés?» | −10,8 (+4,9) | −4,0 dB | −13,9 (0,0) |
  | 19,98–22,62 «¿por qué la evitas…?» | −9,1 (+6,6) | −5,8 dB | −13,9 (0,0) |
  | 36,48–39,76 «¿de qué me sirve…?» | −10,2 (+5,5) | −4,5 dB | −13,9 (0,0) |
  | 46,52–49,16 «Entonces, ¿con eso…?» | −9,9 (+5,8) | −5,0 dB | −13,9 (0,0) |
  | Gabriel (resto) | −15,7 | — | −13,9 |

- **Mezcla de prueba** `control_v1/056_v3_1080_s25h_mezcla_prueba.wav`: −13,9 LUFS, pico −0,4 dBFS. La versión limitada (`…_limitada.wav`) da −13,9 LUFS y pico −1,2 dBFS. La voz sola da −13,9 LUFS y pico −1,0 dBFS. La música va a −32,6 LUFS.
- **Aviso:** en el `.aep` el compresor actúa *antes* que los Niveles de audio de la capa. Las bajadas se calcularon simulando ese orden. Conviene comprobarlo al oído en la vista previa.
No se exportó el vídeo.

### s25h (cont.) · Música desde el principio y sin crecer (2026-12-09)
- **Cambio del editor:** la música suena desde el principio.
  - La capa «MUSICA · 01 Epic Classic Violin Solo» empieza en **−1 s**, para saltar el segundo de silencio del archivo. Ocupa de 0 a 57 s.
  - Fade in de **0,2 s**, así el gancho ya tiene música.
  - El final de la canción cae en **≈52,9 s**. De ahí a LA CLAVE no hay música: la canción se apaga sola, sin fade out por keys.
- **Corrección del editor:** «más adelante suena muy dura», porque la canción crece.
  - La base baja **3 dB**, de −20 a **−23 dB**.
  - Se midió el volumen a corto plazo (ventanas de 3 s) y se compensó con keys lineales suaves, de 1 dB/s como mucho: 30 s −23 · 32 −23,3 · 34 −24,0 · 36 −25,0 · 38 −25,0 · 40 −25,6 · 42 −25,8 · 44 −25,7 · 46 −23,7 · 48–50 −23,6 · 52 −23,4 · 54 −23.

  | Música | Pico de volumen a corto plazo (3 s) | Integrado |
  |---|---|---|
  | Antes (s25g: −20 dB, desde 6,8 s) | −28,6 LUFS, a los 51,6 s | −32,6 |
  | Después (s25h) | **−34,3 LUFS**, a los 43,8 s: nunca más de ≈ −34, unos 20 dB por debajo de la voz | −36,6 |

- **Mezcla de prueba s25h** (voz con el entrevistador igualado y la música nueva): −13,9 LUFS, pico −0,6 dBFS. Con el limitador del export: −13,9 LUFS, pico −1,2 dBFS.
No se exportó el vídeo.

## Para cuando vuelva el editor (2026-12-09, cierre ~03:00)
Proyecto vigente: `04_PROYECTOS/AE/056_SUENO-Y-CAFEINA_v3_1080.aep`, en 1080×1920 y guardado a las 02:56. El v2 en 4K queda de respaldo. No se exportó nada.
Hecho hoy:
- paso a 1080 (fuentes ProRes de la SDR709, mates de roto en 1080);
- franjas de izquierda a derecha;
- salidas en todo;
- rotos revisados;
- CAFÉS, DURMIENDO y LA CLAVE rediagramados;
- puntuación;
- SFX del plugin a −9 dB;
- voz limpia de Adobe Podcast con compresor (−14 LUFS);
- entrevistador igualado;
- música desde el inicio, bajada y sin crecer.
Última mezcla de prueba: `control_v1/056_v3_1080_s25h_mezcla_prueba_limitada.wav`.

Pendientes:
1. Escuchar s25h y comprobarla en la vista previa de After (el compresor se simuló con ffmpeg).
2. B-roll: revisar `03_RECURSOS/BROLL/REVISION_COHERENCIA_056.md` y `hoja_coherencia.png`.
   - Coherentes: P1 (adelantar su entrada a 6,85), P2B y P3.
   - No coherentes: Manchester (22,77) y Spider-Man (32,0). P4 también está marcado, pero lo eligió el editor (DURMIENDO): confirmar con él.
   - Falta B-roll en «trabajar, entrenar» (4,89–6,85).
   - Para buscar películas nuevas, el editor tiene que iniciar sesión en Pinterest en el navegador. Las descargas van con su OK.
3. Después: motion blur al final, revisión final y export DESDE AFTER con limitador −1 dBTP, con el OK del editor.
4. Al cerrar el 056: limpieza del sistema de reglas (REGLAS_VIGENTES por rol).

## s26 · Coherencia del B-roll + motion blur (2026-12-09, tras el corte de luz)
- **Proyecto:** AE tenía abierto el `056_SUENO-Y-CAFEINA_v3_1080.aep`, guardado y sin aviso de recuperación.
- **P1 cafés:** la entrada pasa de 6,60 a **6,867**, el frame 206, con «¿Cuántos» en 6,87 y «cafés» en 7,09.
  - La salida se queda en 8,60.
  - Su transición «negativo» de entrada pasa a 6,833.
  - El ROTO · BROLL 06, que está apagado, se recortó igual.
- **NUEVO «entrenar»:** precomp `BROLL · 10 · entrenar · AMERICAN-PSYCHO comba`, de 5,90 a 6,867, empalmado con P1.
  - Tramo del clip: 10,2–11,17 s, Bale saltando a la comba a contraluz.
  - El clip trae bandas negras propias (imagen útil de 576×464). Se escaló al 413,8 % para recortarlo a 9:16 a pantalla completa, sin deformar.
  - Grade igual que las otras películas: Unsharp 40/1,4 y Contraste +6.
  - Lleva la transición «negativo» de entrada; la unión con P1 la hace la entrada de P1.
  - El subtítulo «trabajar, entrenar?» sale en 6,833, antes del corte (antes salía en 6,867).
- **Manchester apagado, no borrado:** en su sitio, de 22,767 a 24,433, va `BROLL · 11 · noche coche · NIGHTCRAWLER`.
  - Tramo del clip: 0,0–1,67 s, el coche rojo cruzando de noche, hasta el corte a Gyllenhaal.
  - Va con **bandas negras**, escalado al 150 % y a lo ancho, sobre un sólido negro. Con el recorte 9:16 se perdía el coche, que ocupa todo el ancho.
  - Mismo grade. Usa las transiciones de entrada y salida de BROLL 04.
  - No se añadieron SFX nuevos.
- **Spider-Man 2 (32,0) se queda.**
- **Motion blur:** activado en 175 capas de `056_MAIN`: las 3D que ve la cámara, las que tienen keys o expresiones en la transformación y los textos. También el interruptor de la comp (obturador de 180°, 16 muestras).
  - Ningún precomp tiene animación interna.
  - Comprobado: en los golpes de cámara se ve la estela; los textos en reposo (2,0 y 18,0 s) salen nítidos.
- **Hoja:** `control_v1/s26/056_v3_1080_s26_HOJA_CONTROL.png`.
- **Pendiente:** export desde AE cuando el Director lo apruebe. Falta saber el número de semana: la ficha tiene «Semana:» vacío.

## s26b · Nightcrawler sin tramo negro (2026-12-09)
- **Revisión del Director:** a 23,6 s el plano se quedaba casi negro, porque el coche ya había pasado.
- El clip es un montaje rápido y no tiene ningún plano continuo de 1,67 s con el coche o la ciudad. Los únicos planos del coche son 0,00–0,67 s y 0,90–1,67 s; entre medias hay un barrido oscuro.
- **Solución:** el precomp BROLL · 11 tiene ahora dos capas, «NC A», con el tramo 0,00–0,67, y «NC B», con 0,90–1,68. Las dos van al **115 %** (≈13 % más lentas), así ocupan justos los 50 frames y se salta el barrido oscuro.
- El coche se ve todo el tiempo (hoja `control_v1/s26b/056_v3_1080_s26b_nightcrawler_sheet.png`). Bandas negras, grade y transiciones sin cambios.
- **«Entrenar» (BROLL · 10):** sin tocar. El Director avisa de que el clip no es Christian Bale (es un fan-edit); lo consulta con el editor.
- **Export:** en espera del OK del Director y del número de semana.

## s26c · Creed y menos B-roll (2026-12-09, decisiones del editor)
- **Creed** (Michael B. Jordan corriendo) sustituye a Bale en el tramo de 5,90 a 6,867, en el precomp nuevo `BROLL · 12 · entrenar · CREED Jordan corriendo`.
  - Del clip `06_entrenar_CREED_jordan-corriendo.mp4` se usa el tramo **0,15–1,12 s**, un solo plano de Jordan corriendo de cuerpo entero, lejos del fundido a Stallone (≈2,4 s).
  - El clip ya viene en 9:16 (576×1024) y se escaló al 187,5 %. Tratamiento igual que las otras películas: Unsharp y Contraste +6.
  - La transición de entrada «negativo» es la misma de antes. Bale está apagado, no borrado.
- **«Hay mucho B-roll innecesario».** Apagados, sin borrar:
  - P2B, el reloj en el volante (20,1–21,9), y sus transiciones de entrada y salida;
  - Nightcrawler (22,77–24,43), con sus bandas y sus transiciones (las de BROLL 04).

  Ninguno de los dos llevaba SFX. Manchester sigue apagado. En esos dos tramos se ve la toma de Gabriel: no hay huecos negros ni transiciones sueltas.
- **Bloque «¿después / de las / 2?»** del editor, ahora sobre la toma: no se movió. Se leía con poco contraste sobre el cielo claro, así que se subió un poco la legibilidad:
  - sombra: 147,9 → 185;
  - resplandor de legibilidad: 71,4 → 115, con suavidad de 70 → 85.
- **Hoja:** `control_v1/s26c/056_v3_1080_s26c_HOJA_FINAL.png`.
- **Export pendiente** del OK del Director: `05_EXPORTS/056_GABRIEL-FERNANDEZ_REEL_SEMANA-03_SUENO-Y-CAFEINA_v3.mp4`, con limitador de −1 dBTP.

## s27 · EXPORT v3 (2026-12-09)
- **Archivo:** `05_EXPORTS/056_GABRIEL-FERNANDEZ_REEL_SEMANA-03_SUENO-Y-CAFEINA_v3.mp4` (308 MB).
- **Cómo se renderizó:**
  - La cola de render de AE lanzada por script vuelve a dar **ERR_STOPPED** al instante, sin ningún diálogo abierto.
  - Se renderizó desde After con **aerender** de AE 2026 (mismo motor), sobre el .aep guardado: comp 056_MAIN, plantilla «Best Settings» (motion blur en las capas marcadas) y salida «H.264 – Match Render Settings – 40 Mbps». Tardó 6 min 19 s, 1825 frames.
  - El aviso final «conexión interrumpida» de aerender es posterior al render y no afecta al archivo.
  - Después, con ffmpeg: el vídeo se copia sin recomprimir; el audio pasa por el limitador de pico verdadero −1,5 dB (con sobremuestreo ×4) y sale en AAC a 320 kb/s, con faststart.
- **Comprobación:**

  | Dato | Valor |
  |---|---|
  | Duración | 60,83 s |
  | Formato | 1080×1920, 30 fps, H.264 Main a 42 Mb/s, bt709 |
  | Audio | AAC LC a 320 kb/s, 48 kHz, estéreo |
  | Loudness | **−14,5 LUFS** integrado |
  | True peak | **−1,5 dBTP** (el render de AE ya salía así, por el límite de salida del compresor de voz) |

- **Hoja con 6 frames** (gancho, CAFÉS, cortisol, DURMIENDO, horizonte, LA CLAVE): `04_PROYECTOS/AE/control_v1/s27/056_v3_EXPORT_6frames.png`.
- **Pendiente:** en 05_EXPORTS queda el intermedio `_render_AE_056_v3_sin_limitador.mp4` (323 MB), sin borrar. Decide el editor.

## s28 · Correcciones de Frame.io, puntos 1 y 2 (2026-12-09)
- **Transiciones.** El flash normal pasa a ser la transición de base: sólido blanco 1080×1920 con opacidad 0→100→0 en 4 frames, con el pico en el corte.
  - Hay flash en 8 cortes: BROLL 05 (32,00 / 33,40), BROLL 06 P1 cafés (6,867 / 8,60), BROLL 08 (37,267 / 39,30) y BROLL 09 (47,30 / 49,60).
  - Las capas «negativo» de esos cortes quedan apagadas, no borradas.
  - El negativo solo se mantiene en la entrada de Creed (5,867).
- **Subtítulo que saltaba.** Se apagó «SUB · 18 V1 · después de las 2?», que repetía la frase abajo entre 21,9 y 22,767.
  - El bloque diagramado del editor (3 capas) ahora dura hasta 22,767, cuando entra «Ya después viene», y sale con su propia animación GF. No se movió.
- **Hoja:** `04_PROYECTOS/AE/control_v1/s28/s28_sheet.png`.
- **Pendientes:** el punto 3 (iconos de 46,4 con emoji y glass) y el 4 (B-roll de IA para DURMIENDO) esperan material del editor. Sin export.

## s29 · Frame.io punto 4: DURMIENDO con B-roll de IA (2026-12-09)
- **Precomp nuevo:** `BROLL · 13 · durmiendo · IA almohada`. Es un duplicado de BROLL 09 con el mismo tratamiento (Unsharp + Contraste), así que conserva su efecto 3D, su cámara y su motion blur.
  - Lleva el clip `03_RECURSOS/BROLL/IA/IA_durmiendo_hf_20260528_214235.mp4` (1080×1920 a 24 fps, al 100 %, sin audio).
  - Usa el tramo **3,6–5,9 s** del clip: el reloj se ve todo el rato y él se tapa la cara con la almohada y luego la aparta.
  - Va en el tramo 47,30–49,60, con flash normal de entrada y de salida (las capas del s28).
- **Apagados, sin borrar:** `BROLL · 09 · autocuidado · PROPIO P4` y `ROTO · BROLL 09`.
- **Texto:** el bloque «ya podría estar bien / DURMIENDO / bien?» va delante, sin roto, en su posición de siempre. Queda sobre la cortina y no tapa ni el reloj ni la cara.
- **Hoja:** `04_PROYECTOS/AE/control_v1/s29/s29_sheet.png` (47,3 · 47,8 · 48,5 · 49,1 · 49,6).
- Sin export. El punto 3 (emojis) sigue en espera.

## s30 · Frame.io punto 3: emojis de Apple con glass real (2026-12-09)
- **Tras el cierre de AE:** se abrió el .aep normal, no una recuperación. El s28 (flash, negativo solo en Creed, SUB 18 apagado) y el s29 (DURMIENDO con IA) estaban guardados.
- **Iconos de 46,4:** se cambió la fuente de las tres capas de icono, conservando su animación.
  - Emojis de Apple usados (PNG de 160 px con alfa):
    - Dormir: 😴 `apple_sleeping-face_1f634.png`;
    - ADN: 🧬 `apple_dna_1f9ec.png`;
    - Entreno: 🏋️‍♂️ `apple_man-lifting-weights_…png`.
  - Escala 42,57 dentro de un null al 161,5 %, es decir, **≈68,8 % efectivo** (~110 px en pantalla). Nunca pasan del 100 %.
  - Al icono de entreno se le quitó el efecto Relleno blanco que tenía el icono de línea y se le puso la misma sombra que a los otros.
- **Círculos glass:**
  - Debajo de cada nodo hay una capa de ajuste con forma de círculo, «… · glass desenfoque», con Fast Box Blur de radio 18 y 3 iteraciones. Desenfoca solo el fondo que queda dentro del círculo y sigue la opacidad y el parent del nodo.
  - El nodo lleva relleno blanco al 12 %, borde blanco de 1,5 px al 55 %, un grupo «brillo arriba» (elipse blanca al 14 % en la parte superior) y una sombra suave.
- Las flechas y la etiqueta «Dormir» no se movieron.
- **Hoja:** `04_PROYECTOS/AE/control_v1/s30/s30b_sheet.png`, más el zoom `s30b_zoom_46_4.png`. Sin export.

## s31 · Emojis ELEGIDO_ y DURMIENDO tranquilo (2026-12-09)
- **AE:** el .aep v3_1080 estaba abierto con todo lo de s28, s29 y s30. No faltaba nada.
- **Emojis:** las 3 capas usan ahora los archivos `ELEGIDO_1/2/3` de GRAFICOS/EMOJIS. Son idénticos (mismo md5) a los apple_ que ya estaban puestos, así que se ven igual; escala 42,57 (≈68,8 % efectivo).
- **Export v4 lanzado y DESCARTADO:** el editor cambió DURMIENDO cuando el render ya estaba en marcha. Se borrará al terminar.
- **DURMIENDO (corrección del editor):** se usa la **última parte del clip, 7,7–10,0 s**, en la que está quieto y tranquilo.
  - Sin almohada: el editor dijo «ahí tira la almohada y se ve raro», y tiene que encajar con «durmiendo bien».
  - Va a velocidad normal, sin ralentizar; el clip llega hasta 10,04 s, así que cubre los 2,3 s.
  - Precomp renombrado a `BROLL · 13 · durmiendo · IA quieto`.
- El reloj y la cara se ven siempre; el texto queda sobre la cortina.
- **Hoja:** `04_PROYECTOS/AE/control_v1/s31/s31_sheet.png` (47,4 · 48,0 · 48,5 · 49,1 · 49,5). Falta el OK del Director para exportar la v4.

## s31b · El bloque «¿después / de las / 2?» baja a la zona de subtítulos (2026-12-09)
- **Corrección del editor:** el bloque se había puesto arriba a la izquierda para no tapar el B-roll del coche. Sin el coche, la toma es la de Gabriel y el bloque va en la zona de subtítulos de siempre.
- **Cambio:** las 3 capas se movieron juntas, +204,8 en X y +684,2 en Y.
  - El conjunto queda centrado en 540,1097, a la misma altura que «Ya después viene» (540,1100).
  - Tamaño, separaciones, sombra y animación GF de entrada y salida, sin cambios.
  - No tapa la cara y no hay salto de posición al pasar a «Ya después» (21,5 · 22,5 · 22,8).
- **Render v4 descartado:** se borró `_render_AE_056_v4_sin_limitador.mp4`. No llegó a hacerse el mp4 final. Queda el intermedio de la v3, sin tocar.
- **Hoja:** `04_PROYECTOS/AE/control_v1/s31/s31b_sheet.png` (20,7 · 21,5 · 22,5 · 22,8 · 47,4 · 48,0 · 48,5 · 49,1 · 49,5). Falta el OK para la v4.

## s32 · EXPORT v4 (2026-12-09)
- **Archivo:** `05_EXPORTS/056_GABRIEL-FERNANDEZ_REEL_SEMANA-03_SUENO-Y-CAFEINA_v4.mp4` (307 MB).
- **Cómo se hizo:**
  - aerender sobre el .aep guardado: plantillas «Best Settings» y «H.264 – 40 Mbps», 1825 frames en 57 s (más rápido que la v3 por la caché).
  - Después, con ffmpeg: el vídeo se copia sin recomprimir y el audio pasa por el limitador de pico verdadero, con salida en AAC 320 y faststart.
- **Comprobación:**

  | Dato | Valor |
  |---|---|
  | Duración | 60,83 s |
  | Imagen | 1080×1920, 30 fps |
  | Vídeo | H.264 Main a 42 Mb/s |
  | Audio | AAC 320, 48 kHz |
  | Loudness | **−14,5 LUFS** integrado |
  | True peak | **−1,5 dBTP** |

- **Hoja del mp4 final:** `04_PROYECTOS/AE/control_v1/s32/056_v4_EXPORT_6frames.png` (6,87 · 21,5 · 29,0 · 46,4 · 48,5 · 60,5) y zoom de los emojis `v4_zoom_46_4.png`. Se ven todos los cambios: flash, bloque «2?» abajo, emojis en glass y DURMIENDO tranquilo.
- **Intermedios:** el de la v4 está borrado. El de la v3 (`_render_AE_056_v3_sin_limitador.mp4`) sigue en la carpeta, porque no se pidió borrarlo.
