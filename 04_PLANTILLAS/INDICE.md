# Índice de plantillas reutilizables

Proyecto: `04_PLANTILLAS/AE/GF_PLANTILLAS.aep` (AE 2026). Carpetas: `00_PLANTILLAS` (comps PL_) · `01_PRECOMPS` ·
`02_FOOTAGE` · `03_SFX` · `04_IMAGENES` · `99_SOLIDOS`. Todo el material está copiado en `04_PLANTILLAS/AE/(Footage)`.
Para usar una: en el proyecto del reel, Archivo → Importar → GF_PLANTILLAS.aep (o `project.merge`), quedarse con la comp
necesaria y cambiar textos/fotos. Ordenar con `06_HERRAMIENTAS/scripts/ae_ordenar_plantillas.jsx` al añadir nuevas.

| Comp | Para qué | Tipo de video | Nació en |
|---|---|---|---|
| PL_TACHAR_ITEMS_GLASS (tres cafes) | Objetos en tarjetas glass que se tachan con X roja (trim paths) | A cámara / POV | 001 Tres cafés |
| PL_CICLO_HORMONAL_4_NODOS | Ciclo testosterona-grasa-estrógeno-cortisol con iconos y glow | Todos | 001 |
| PL_CICLO_2_NODOS (grasa-estrogeno) | Ciclo corto de 2 nodos | Todos | 001 |
| PL_CHAT_BURBUJAS | Pregunta del público en burbujas tipo iMessage | POV | 001/002 |
| PL_CTA_COMENTARIO_IG | Caja de comentario de IG escribiendo la palabra (TESTO) | Todos (cierre) | 001 |
| PL_GRAFICA_LINEAS_HORMONAS | Gráfica de líneas en tarjeta blanca (cortisol/testo/músculo) | A cámara | 001 |
| PL_PROCESO_3D_RESULTADO_CLIENTE | Tarjeta de resultado (−18 lb…) + tarjeta del cliente | Todos | 002 |
| PL_GLASS_FOTO_DOCTOR / ENTRENADOR / NUTRICIONISTA | Foto de profesional en tarjeta glass | Todos | 002 |
| PL_ICONOS_GLASS_GLOW_x4 (dormir-energia-deseo-motivacion) | 4 iconos 3D en baldosas glass con resplandor | Todos | 004 Bien para tu edad |
| PL_ICONOS_GLASS_GLOW_x4 B | Variante (comp de control del icono "dormir") | Todos | 004 |
| PL_ANALISIS_SANGRE_3D (MG · ANALISIS) | Hoja de análisis en 3D, cámara recorre filas resaltadas (1080×960) | A cámara | 003 Análisis normales |
| PL_PANTALLA_DIVIDIDA_ANALISIS | Análisis arriba + A-roll abajo + barra de progreso (cambiar el A-roll) | A cámara | 003 |
| PL_COLLAGE_RESULTADOS_1300 | Collage de antes/después en rejilla + "1,300 hombres" | A cámara / Motivacional | 003 |
| PL_CIFRA_GIGANTE_FONDO | Pleno negro con cifra gigante al 40 % y frase encima (**no en POV**) | A cámara | 003 |
| PL_CONTADOR_GLASS | Tarjeta glass oscura con cifra que cuenta (expresión `ease`, comas) + sufijo pequeño («$2,000 /mes») y resplandor del tema | Todos (POV: encima del plano) | 055 |
| PL_BARRAS_COMPARA_GLASS | Comparación en barras que crecen (etiqueta · barra · valor, contador opcional) + X roja de PL_TACHAR que apaga las filas tachadas; la tarjeta sale en cuanto termina la X | Todos (POV: encima del plano) | 055 |
| PL_CHECKLIST_GLASS | Lista con checks cian dibujados (recortar trazados) y texto que entra en su palabra | Todos (POV: encima del plano) | 055 |
| PL_HORIZONTE_PASOS | Horizonte curvo (borde de luz + brillo) con veladura gris transparente debajo y halo; por paso, círculo blanco con icono negro (pop) + 2 líneas; el último puede entrar rodando. Va entre la toma y el roto de la persona. `gf_horizonte_lib.jsx` → `GFHorizonte(comp, o)` | Metas / pasos / beneficios en secuencia (POV y a cámara) | 056 v2 |
| PL_PALABRA_ICONO_PUNTO | Baldosa glass blanca con icono negro posada en la esquina o tilde de la palabra gigante + línea desde el borde izquierdo que acaba en un punto. `gf_palabra_icono_lib.jsx` → `GFPalabraIconoPunto(comp, o)` (iconos vectoriales: taza, luna, rayo, pesa) | Palabra-concepto con icono claro | 056 v2 |
| GLASS v2 | Mejora en sitio una tarjeta de `gf_glass_lib`: cuerpo oscuro denso, borde de luz en 2 esquinas, mancha de color difusa detrás, reflejo de esquina y CC Light Sweep. `gf_glass_v2_lib.jsx` → `GFGlassV2(comp, base, {w,h,r,color})` | Todas las tarjetas glass desde el 2026-12-07 | 056 v2 |

Las tres PL_ del 055 (y las de los reels siguientes) se generan por script con la librería
`04_PLANTILLAS/AE/scripts/gf_glass_lib.jsx` (`GFGlass(comp)` → `G.contador()`, `G.barras()`, `G.checklist()`, `G.baldosa()`, `G.ctaIG()`):
en un reel nuevo es más limpio llamar a la función con sus textos/tiempos que importar la comp. Vistas previas en `04_PLANTILLAS/GRAFICOS_GLASS/PL_*_preview.png`;
las comps se rehacen con `04_PLANTILLAS/AE/scripts/crear_PL_055.jsx`.

Precomps de apoyo (en `01_PRECOMPS`): `PRE · HOJA análisis (rotuladores por fila)` y precomps de los iconos/tarjetas.

## Recursos sueltos
| Recurso | Dónde | Para qué |
|---|---|---|
| Iconos 3D (cortisol, estrógeno, grasa, testo, dormir, energía, deseo, motivación) | `04_PLANTILLAS/ICONOS/` | Tarjetas glass / ciclos |
| glass_cards.py | `05_REFERENCIAS/EDITABLES_SEMANA-01/002_REEL_DISCIPLINA-ANTONIO/RESOURCES/PROFESIONALES_GLASS/` | Genera tarjetas glass PNG con alpha |
| Fotos de clientes (Antonio, Camhi, Edgar…) | `04_PLANTILLAS/AE/(Footage)` | Collage de resultados |
