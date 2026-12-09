# Formato POV / pregunta-respuesta con gráficos encima

Fuente: video de referencia que envió Sago (2026-12-06): "105.000 seguidores con un solo video · Comenta VIRAL"
(58,6 s, 720×1280, 30 fps). Imágenes: `FORMATO_EJEMPLOS/ref_viral_105k_1fps.png` y `ref_viral_105k_detalle.png`.

> **Ojo (palabras de Sago):** "Esto no es para el estilo visual. Es para que entiendan la edición de ese formato,
> con la estética de letras y colores de Gabriel."
> Se copia **la edición** (ritmo, qué se pone, dónde y cuándo). **No se copia** su tipografía serif ni su amarillo:
> en los reels de Gabriel todo va en Helvetica Neue Medium blanco, glass y los acentos de ESTILO_GABRIEL.md.

## 1. Estructura
- En la referencia: un solo plano continuo. **En Gabriel SÍ hay B-roll** (corrección 2026-12-07): **Los POV sí llevan B-roll** (dato del cliente, 2026-12-07): inserciones de escenas de películas o planos que ilustran lo que dice. Fuentes: Pinterest (frames), buscadores de escenas de cine por tema, y ClipCafe para frases o momentos concretos. Siguen prohibidos los sólidos y las animaciones a pantalla completa.
- Formato conversación: alguien en cámara/fuera de cuadro pregunta, el protagonista responde. Se ve la mano del que graba.
- La pregunta de entrada se diagrama grande (gancho) y el resto es respuesta con gráficos que ilustran cada dato.
- Cierre: CTA "Comenta VIRAL" con caja de comentario de Instagram escribiéndose. El protagonista hace un gesto con la mano
  hacia arriba justo en el CTA (igual que Gabriel en el 052 → el CTA se pone donde y cuando él señala).

## 2. Subtítulos
- Una línea a la altura del pecho, 2–4 palabras (= V1 del catálogo).
- **Las preguntas clave** van compuestas: pequeño arriba / GRANDE / pequeño abajo
  ("¿Cuál es la / **mejor hora** / para publicar en Instagram?", "¿Cuántos / **seguidores** / puedo ganar en 30 días?") = V5.
- Cifras dentro de la línea ("Entre 50 segundos", "1 minuto y 20", "con 1 video y 130.000").
- En Gabriel: mismo esquema pero con Helvetica Neue Medium 90 px, tracking −55, blanco, énfasis por tamaño.

## 3. Gráficos (lo importante del formato)
**Nunca a pantalla completa, nunca un sólido de fondo, nunca cortan la toma.** Son pequeños, de línea fina, y van
**encima del cuerpo o junto a las manos**, ocupando como mucho el tercio central-bajo del cuadro:
| Momento | Gráfico | Dónde |
|---|---|---|
| "mejor hora" | icono reloj en círculo punteado | junto a la mano que sostiene el vaso |
| "retención" | gráfica de línea quebrada + palabra | sobre el pecho/regazo |
| "y más de 5" | campana de Gauss con zona verde y eje 1–5 | sobre el regazo |
| "50 segundos / 1 minuto y 20" | reloj de arena + barra de tiempo 30s/60s/90s con "tiempo ideal" | a lo ancho, a la altura de las manos |
| "más a tus seguidores" | diagrama Seguidores / No seguidores con foto de perfil en círculo | bajo los subtítulos |
| "con 1 video y 130.000" | tarjeta de perfil de IG con **contador animado** de seguidores (105k → 130k) | tercio bajo |
| "solamente con… 1 mes" | check-list que se va sumando ("◆ 1 mes", "6 videos") | bajo la tarjeta |
| CTA | caja de comentario de IG escribiendo la palabra | tercio bajo |
- Entran con animación corta (aparecer + trazo que se dibuja / contador), se quedan lo que dura la frase y salen.
- Cada dato importante = un gráfico. Ritmo: algo nuevo en pantalla cada 2–4 s.

## 4. Traducción a Gabriel (cómo lo aplicamos en los POV)
- Gráficos en **glass** (tarjeta glass oscura / baldosa con icono jelly) o de línea blanca fina, con los acentos de su paleta
  (azul, morado, rosa, cian, ámbar), nunca amarillo serif.
- Iconos que falten: Higgsfield por navegador, fondo blanco, y pasarlos a glass.
- Cifras con **contador** (V7 del catálogo). Dinero, mg de cafeína, horas de sueño, nivel de testo → gráfico pequeño encima.
- Tarjeta de perfil de IG de **@gabrielfernandezreal** para el CTA de seguir (052) y caja de comentario para CTA de palabra.
- Plantillas que ya sirven: `PL_ICONOS_GLASS_GLOW_x4`, `PL_CTA_COMENTARIO_IG`, `PL_TACHAR_ITEMS_GLASS`, `PL_GRAFICA_LINEAS_HORMONAS`
  (reducida, sin fondo blanco), `PL_CHAT_BURBUJAS`. No sirven en POV: `PL_CIFRA_GIGANTE_FONDO`, `PL_PANTALLA_DIVIDIDA_ANALISIS`, collage con fondo.
- "Pantallas de fondo plano" = **sólidos**. En POV no se mete ningún sólido de color/blanco/negro tapando la toma.
