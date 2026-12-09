# Referencia 005 · «de mucho / ESTRÉS / prolongado»: icono, línea y punto (0:12,2–0:13,6)

**Fuente:** el editor la mandó el 2026-12-07 diciendo «me parece genial, la animación del punto y todo».
- **Imagen:** `FORMATO_EJEMPLOS/ref_estres_icono_punto_linea.png`.
- **Frames a 15 fps:** `05_REFERENCIAS/REFERENCIAS_EXTERNAS/005_ESTRES_0-13/`.

## Diagramación
- **V5 escalonado, con interlineado pegado:**
  - «de mucho», pequeña (≈90 px), a la izquierda arriba;
  - «**estrés**», gigante (≈2,3× la pequeña);
  - «prolongado», pequeña, alineada a la derecha abajo.
  - Las tres casi se tocan: la grande muerde las de arriba y abajo.
- **Icono en baldosa glass blanca:**
  - cuadrado redondeado de ≈150 px, blanco translúcido brillante con sombra suave, con un icono negro sólido (nube de tormenta con rayo);
  - va arriba a la derecha de la palabra grande, **posado sobre la tilde de la «é»**: la tilde cruza la esquina inferior izquierda de la baldosa;
  - el icono juega con la letra en vez de ir suelto en otro sitio.
- **Línea y punto:**
  - una línea blanca fina (≈2 px) entra desde el borde izquierdo de la pantalla, a la altura de la línea de abajo;
  - termina en un **punto** (círculo blanco pequeño con centro oscuro, ≈14 px) justo antes de «prolongado»;
  - conecta el bloque con el borde y da aire editorial.

## Animación (tiempos del 005)
| t | Qué pasa |
|---|---|
| 12,20 | «de mucho» entra en fundido (motor palabra a palabra) |
| 12,47 | «estrés» entra desde abajo (≈+40 px), con fundido y desenfoque. En el mismo frame la baldosa aparece pequeña (≈40 %) |
| 12,53 | la baldosa termina el pop hasta 100 % (overshoot leve). «estrés» se asienta |
| 12,93 | entra «prolongado» |
| 13,20–13,53 | la línea se dibuja de izquierda a derecha (≈0,33 s, trim path con curva rápida-lenta) y al llegar aparece el punto con pop |
| 13,67 | corte seco a la siguiente pantalla |

Mientras tanto el A-roll hace un empuje lento de cámara, pero el texto se queda fijo.

## Cómo reutilizarlo
- **Cuándo:** en palabras-concepto con carga (estrés, cortisol, insomnio, energía) que tengan un icono claro.
- **Plantilla para crear:** `PL_PALABRA_ICONO_PUNTO`, con baldosa glass, línea y punto y su control de tiempos.
