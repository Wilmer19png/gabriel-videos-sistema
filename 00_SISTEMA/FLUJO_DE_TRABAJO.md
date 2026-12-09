# Flujo de trabajo · reels de Gabriel Fernández

Cómo trabaja el sistema, de la llegada del material crudo a la entrega. Quién hace qué, qué entrega cada uno y cómo aprende de cada corrección.

```
           ┌──────────── EDITOR (tú) ─────────────┐
           │ material · tipo de video · correcciones│
           └───────────────┬──────────────────────┘
                           ▼
                 00 · DIRECTOR  ◄──── aprende (CORRECCIONES)
     ┌──────────┬──────────┼──────────┬───────────┬───────────┐
     ▼          ▼          ▼          ▼           ▼           ▼
 01 TRANSC.  02 CORTE  03 B-ROLL  06 ICONOS  04 MOTION  05 REVISIÓN
 (Whisper)  (Premiere) (curador) (Higgsfield) (After)    DE TEXTOS
     └──────────┴──────────┴──────────┴───────────┘           │
                           ▼                                   │
              revisión del Director (frames) ◄─────────────────┘
                           ▼
              export DESDE AFTER → editor → Frame.io → correcciones
```

## 1. Reglas de oro
1. **El editor manda.** Lo que corrige se guarda como regla y no se repite (§5).
2. **Primero se pregunta el tipo de video:** A cámara, POV o Motivacional. Todo depende de eso (B-roll, plantillas, reglas).
3. **Siempre 1080 × 1920.** Nunca se trabaja en 4K.
4. **Un reel a la vez por cadena; un solo chat toca After Effects.**
5. **Nada sale sin revisión del Director** con frames de control.
6. Claude nunca escribe contraseñas, compra ni descarga sin el OK del editor. El editor inicia sesión él mismo.

## 2. Los chats (uno por rol, se reutilizan)
| Chat | Rol | Entrega |
|---|---|---|
| `00 · DIRECTOR · Reels Gabriel` | Reparte, revisa, aprende y habla con el editor | Encargos, revisiones y reglas guardadas |
| `01 · TRANSCRIPCIÓN · un reel a la vez` | Agente `transcriptor` | `02_TRANSCRIPCION/` (txt, SRT y JSON por palabra) |
| `02 · CORTE · Premiere` | Agente `cortador` | Secuencia `NNN_SLUG_CORTES` 1080×1920 y B-roll colocado |
| `03 · B-ROLL · Curador` | Agente `curador-broll` | Lista de inserciones con tiempos y archivos descargados |
| `04 · MOTION · After Effects` | Agente `montajista-motion` | Comp final, hojas de control y export |
| `05 · REVISIÓN DE TEXTOS · Aprendizaje` | Estudia la diagramación del editor (no edita) | `APRENDIZAJE_DIAGRAMACION.md` y guía visual |
| `06 · ICONOS · Higgsfield` | Iconos y recursos desde el navegador | PNG con croma verde → glass |

- Nombre de los chats: `NN · ROL · detalle`. No se abren chats nuevos por reel.
- **Los chats no comparten memoria:** todo se escribe en la carpeta del reel y en su ficha `00_SISTEMA/BITACORA/NNN_SLUG.md`. El Director pasa el encargo al siguiente con un mensaje.

## 3. El flujo de un reel, paso a paso
**0 · Llegada.** El editor deja el material en `01_MATERIAL_ENTRANTE/NNN_REEL_SLUG/…_TOMA-N.MOV`.

**1 · Ingesta (Director).**
- Pregunta el **tipo de video**.
- Mueve el material a `02_PRODUCCION/NNN_TIPO_SLUG/01_BRUTOS`, normaliza (HDR → SDR709) y pasa a **1080**.
- Crea la ficha en `BITACORA`.

**2 · Transcripción (01).** Usa Whisper large-v3-turbo con alineado por palabra y corrige la ortografía según `ADN_GABRIEL.txt` (cifra oficial: ~1,400 clientes).

**3 · Corte (02 · Premiere).**
- Secuencia 1080×1920: quita silencios, tomas repetidas y muletillas.
- Ritmo ágil.

**4 · B-roll (03 curador → 02 lo coloca en Premiere).**
- El B-roll **apoya literalmente lo que se dice**, y se usa el **tramo del clip** que coincide con el sentido de la frase.
- Menos es más: si no suma, no va.
- POV: sin fondos planos ni animaciones que corten el B-roll.
- Motivacional: B-roll de Gabriel + **películas con criterio** (actores reconocidos, ~1 cada 12–15 s).
- Cada inserción va en la pista superior, con etiqueta de color y un marcador con su nombre. Si el clip no está, va un **sólido o una capa de ajuste** del largo exacto.

**5 · Paso a After.** «Reemplazar con composición de After Effects» (Dynamic Link).

**6 · Iconos (06, si faltan).**
- Se generan en Higgsfield web (modo unlimited) con **fondo verde croma #00FF00**.
- Se pasan a glass. Los emojis, cuando se piden, son **de Apple**.

**7 · Motion (04 · After).**
- Subtítulos GF diagramados: ver la guía visual de diagramación y `REGLAS_DIAGRAMACION_CASOS.md`.
- Roto que se **usa** de verdad, glass y cámara con Null (zoom en Z, curvas suaves, motion blur al final).
- Todo entra y **sale** animado.
- **SFX del plugin en las frases clave** (−15 dB).
- Música que no compite con la voz.
- Cambiar los marcadores de posición por el B-roll.
- Transiciones **variadas**: el flash normal es la de base; el negativo solo en golpes puntuales.

**8 · Revisión del Director.**
- Hojas de control (`ae_render_frame`) contra `CORRECCIONES.md` y `ESTILO_GABRIEL.md`.
- Si algo falla, vuelve a 04 con instrucciones concretas.

**9 · Export DESDE AFTER** (para que salgan los SFX).
- Con aerender: 1080×1920, H.264 ~40 Mb/s, AAC 320 y limitador −1 dBTP.
- Archivo: `05_EXPORTS/NNN_GABRIEL-FERNANDEZ_REEL_SEMANA-XX_SLUG_vN.mp4`.
- El Director verifica duración, loudness (~−14 LUFS) y frames.

**10 · Entrega y pausa.**
- El editor lo sube a Frame.io. Se **pausa** hasta la aprobación.
- Las correcciones de Frame.io las lee el Director y vuelven al paso 7 → nueva versión `vN+1`.

## 4. Revisión de textos (05) · la fase de aprendizaje de diagramación
El 05 **no edita**: mira lo que el editor corrige a mano y lo convierte en reglas.
1. Compara el **antes** (lo que entregó 04) con el **después** (lo que dejó el editor) bloque a bloque: tamaños, posiciones y huecos en px.
2. Lo apunta en `APRENDIZAJE_DIAGRAMACION.md` con su estado: ☐ por confirmar · ☑ confirmada · ✗ descartada.
3. Cuando el editor la confirma, la regla sube a `CORRECCIONES.md`, a la skill `gabriel-subtitulos`, a `REGLAS_DIAGRAMACION_CASOS.md` y a la guía visual.
4. Antes de cada reel, 04 y 05 leen la **guía visual de diagramación** (artefacto) y `REGLAS_DIAGRAMACION_CASOS.md`.

## 5. Cómo aprende el sistema (después de CADA corrección)
1. **Aplicar** el cambio.
2. **Apuntarlo** en `00_SISTEMA/CORRECCIONES.md`: fecha · reel · regla en una línea · por qué · a qué agente o skill afecta.
3. Si es general, **subirlo** al agente (`.claude/agents/`), a la skill (`.claude/skills/`) y a `ESTILO_GABRIEL.md`. Usar la skill `registrar-correccion`.
4. **Confirmar** al editor en una línea qué regla quedó guardada.
5. Subir los cambios al repositorio (`git push`), **solo desde el PC con la cuenta de GitHub Wilmer19png**. En los demás PC, las reglas se quedan en local.

Orden de autoridad cuando dos reglas chocan: **CORRECCIONES.md > guías de diagramación > ESTILO_GABRIEL.md > skills**.

## 6. Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Reglas aprendidas | `00_SISTEMA/CORRECCIONES.md` |
| Estilo, tipografía y tipos de video | `00_SISTEMA/CONOCIMIENTO/ESTILO_GABRIEL.md` |
| Diagramación: casos, cómo partir y espacios | `00_SISTEMA/CONOCIMIENTO/REGLAS_DIAGRAMACION_CASOS.md` + guía visual |
| Diagramación: estudio de referencias en px | `GUIA_DIAGRAMACION_REFERENCIAS.md`, `DIAGRAMACION_SUBTITULOS.md` |
| Ficha de cada reel | `00_SISTEMA/BITACORA/NNN_SLUG.md` |
| Instalar en un PC nuevo | `00_SISTEMA/INSTALACION_PC_NUEVO.md` |
