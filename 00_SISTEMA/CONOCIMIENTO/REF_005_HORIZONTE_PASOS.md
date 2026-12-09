# Referencia 005 · gráfico «horizonte» para pasos / metas

**Fuente:** el reel propio `005_GABRIEL-FERNANDEZ_REEL_SEMANA-01_MI-HISTORIA-32_v1.mp4`, que mandó el editor el 2026-12-07. El gráfico va de 1:18,4 a ≈1:29. Los frames están en `05_REFERENCIAS/REFERENCIAS_EXTERNAS/005_GRAFICO_1-17/`: `f_79.png` y las hojas de 2 fps y de 5 fps.

## Cómo es
> **Corrección del editor 2 (2026-12-07, manda):** en la versión sobre la toma, por encima del arco NO se oscurece nada. Por debajo, el relleno claro es un degradado que se desvanece hacia abajo. El halo es discreto y sigue al círculo cuando rueda. Los iconos van un poco más grandes (≈60 % del círculo).
> **Corrección del editor (2026-12-07):** el círculo va CENTRADO sobre la línea del arco, TODO el texto va debajo, el fondo es oscuro por encima del arco y el relleno claro por debajo. Esto vale también en la versión sobre Gabriel (veladura).
- **Horizonte curvo:** un arco muy abierto, como el borde de un planeta, que cruza la pantalla de lado a lado a ≈50 % de alto.
  - El borde es una línea fina clara (rim light).
  - Por debajo hay un relleno gris que se oscurece hacia abajo (degradado gris → negro).
- **Resplandor:** sale de detrás del icono, un halo blanco suave hacia arriba, como un amanecer.
- **Icono:** círculo blanco de ≈200 px de diámetro posado sobre la cresta del arco, con un icono negro sólido dentro (bombilla, mano de stop, llama, gráfica que sube).
- **Texto:** 2 líneas centradas bajo el icono, en Helvetica Medium blanca al ≈85 % (algo gris), ≈60 px, con interlineado apretado. Ejemplos: «cómo solucionar / este problema», «dejar de sabotear / tu testosterona», «reprogramar / tu metabolismo», «subir tu / testosterona».
- **Textura:** líneas verticales finas (scanlines) y grano muy sutiles.

## Animación medida a 30 fps (2026-12-07; hojas `hoja_entrada_78.2_30fps.png` y `hoja_cambio_80.4_30fps.png`) — esto MANDA sobre lo de abajo
1. **Entrada del arco:** el arco aparece solo, sin icono, y se queda vacío ≈6 frames.
2. **Chispa:** en la cresta se enciende un punto de luz diminuto (1 frame) y luego un anillo pequeño (1 frame).
3. **El círculo crece** desde ese punto hasta su tamaño final en ≈4 frames (easy ease, sin rebote). A la vez el texto entra en fundido en ≈6 frames, con un desenfoque que se va.
4. **Cambio de paso:** el círculo SE VA RODANDO por el arco (el icono gira con el giro de la rueda), acelerando, y sale por el borde en ≈8 frames mientras el texto se funde. El arco queda vacío ≈3 frames y vuelve la chispa en la cresta con el círculo nuevo.
5. **El editor quiere el círculo moviéndose de IZQUIERDA A DERECHA:** el círculo nuevo entra rodando desde el borde izquierdo hasta la cresta (giro y ease-out), y el que sale sigue rodando hacia la derecha. Todo muy suave.
6. **Resplandor:**
   - es un halo radial MUY suave y amplio (≈2,5× el círculo), gris claro y con poca opacidad (≈30–40 %), más fuerte por encima del círculo, como un amanecer tenue;
   - el borde del arco brilla un poco más cerca del círculo y se apaga hacia los lados;
   - NUNCA un destello blanco fuerte ni una raya de luz a lo largo del arco: el editor lo ve feo (056 v2).

## Animación (un paso cada ≈2,2 s, al ritmo de lo que dice)
1. **Entrada:** primero aparece el arco vacío. A los ≈0,2 s entra el icono con un pop de escala y su resplandor, y el texto aparece en fundido (≈0,2 s).
2. **Cambio de paso:**
   - el icono y el texto salen en ≈0,1 s;
   - el arco queda vacío 1–2 frames;
   - entra el icono nuevo con pop y el texto nuevo en fundido.
3. **Variante del último paso:** el icono entra rodando por el arco desde la izquierda hasta la cresta.
4. Mientras el paso está quieto, el arco y el resplandor «respiran» un poco.

## Cómo lo quiere el editor para los próximos reels
- **Cuándo:** cuando Gabriel habla de **metas, pasos o beneficios en secuencia** (un icono y una frase por paso).
- **Sin el fondo negro:**
  - el A-roll se sigue viendo;
  - el arco con su degradado y su resplandor va **encima de Gabriel**, a la altura de la cabeza o el pecho;
  - el degradado se queda, pero es transparente, una veladura gris que oscurece el fondo por debajo del arco.
- **Profundidad:** Gabriel recortado con roto **delante** del arco. El horizonte queda entre él y el fondo de la cocina, y el icono y el texto van arriba, sin taparle la cara.
- **Iconos:** círculo blanco más icono negro sólido. También puede ir en glass, a decidir con el editor.
- **Plantilla para crear:** `PL_HORIZONTE_PASOS` (control: número de pasos, icono y texto de cada paso, tiempos por marcador).

## Versión del editor (056, 2026-12-07) — MANDA; plantilla `gf_horizonte_lib.jsx` por defecto
- El círculo va CENTRADO sobre la línea del arco (`yCirculo` = 0). Todo el texto va DEBAJO, en 2 líneas centradas: 64 px, interlineado 1,0, blanco al 95 %.
- **Encima del arco:** «veladura oscura», negro al 70 %. Es más fuerte arriba y se suaviza al llegar al arco; el halo suave va delante de ella.
- **Debajo del arco:** «veladura clara», gris medio (0,36) al 55 %, que se apaga hacia abajo. Con un gris muy claro el texto blanco no se lee sobre un suelo luminoso. El borde del arco va al 70 %.
- Gabriel recortado va delante; el rodar de izquierda a derecha y el halo se quedan.

## 2.ª corrección del editor (056 s14, 2026-12-07) · manda sobre lo anterior
- Por encima del arco no se oscurece nada: la toma queda tal cual. La librería ya no crea la veladura oscura.
- Por debajo, el degradado claro sigue la curva del arco: va fuerte en el borde y llega a 0 % unos 300 px más abajo, antes de la mitad del cuadro.
- Halo discreto, hijo de cada círculo: lo sigue mientras rueda. Mide Ø300, con desenfoque 45, al 25 %.
- El icono ocupa ≈60 % del diámetro del círculo. En cada paso se pasa `frac`, la parte del PNG que ocupa el dibujo.
