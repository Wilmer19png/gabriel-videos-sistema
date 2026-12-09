"""Mapa de calor de una toma: confianza por palabra (alineado forzado MMS_FA del plugin GF) + onda de energía del audio.
Sirve para cortar con precisión: cada palabra con su confianza (verde = segura, rojo = dudosa/equivocación) y, entre palabras,
el punto de corte exacto (valle de energía) al fotograma.

Uso (entorno del plugin, que trae torch/torchaudio):
  & "$env:LOCALAPPDATA\\GF-Animaciones\\env\\Scripts\\python.exe" -I 06_HERRAMIENTAS\\scripts\\mapa_calor.py <video> <carpeta_TOMA-N>
Lee <carpeta>/transcripcion.json y escribe en la misma carpeta:
  mapa_calor.json  palabras [w, t0, t1, confianza] + huecos [desde, hasta, corte_en, energía_dB]
  mapa_calor.svg   la imagen (abrir en el navegador)
  mapa_calor.txt   resumen: palabras dudosas, huecos y cortes al fotograma
"""
import json, os, re, subprocess, sys
import numpy as np

GF = os.path.expandvars(r"%LOCALAPPDATA%\GF-Animaciones")
os.environ["PATH"] = os.path.join(GF, "bin") + os.pathsep + os.environ["PATH"]
sys.path.insert(0, os.path.join(GF, "biblioteca", "cortes"))
FPS = 30


def leer_json(p):
    raw = open(p, "rb").read()
    try:
        return json.loads(raw.decode("utf-8"))
    except UnicodeDecodeError:
        return json.loads(raw.decode("cp1252"))


def audio(video):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def main(video, carpeta):
    import torch
    from torchaudio.pipelines import MMS_FA as bundle
    from alinear_palabras import romanizar
    data = leer_json(os.path.join(carpeta, "transcripcion.json"))
    pal = [p for b in data["bloques"] for p in b["palabras"]]
    pcm = audio(video)
    dur = len(pcm) / 16000
    # energía RMS cada 10 ms en dB
    hop = 160
    n = len(pcm) // hop
    rms = np.sqrt(np.mean(pcm[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-10)
    db = 20 * np.log10(rms)
    # alineado por bloques (con margen) para la confianza de cada palabra
    model = bundle.get_model(with_star=False); tok = bundle.get_tokenizer(); ali = bundle.get_aligner()
    res = []
    for b in data["bloques"]:
        ini = max(0.0, b["t0"] - 0.25); fin = min(dur, b["t1"] + 0.25)
        seg = pcm[int(ini * 16000): int(fin * 16000)]
        toks = [romanizar(p["w"]) for p in b["palabras"]]
        keep = [i for i, t in enumerate(toks) if t]
        out = [None] * len(toks)
        if keep and len(seg) > 1600:
            with torch.inference_mode():
                em, _ = model(torch.from_numpy(seg).unsqueeze(0))
                spans = ali(em[0], tok([toks[i] for i in keep]))
            ratio = len(seg) / em.size(1) / 16000
            for i, sp in zip(keep, spans):
                out[i] = [ini + sp[0].start * ratio, ini + sp[-1].end * ratio, float(np.mean([x.score for x in sp]))]
        for p, r in zip(b["palabras"], out):
            if r:
                res.append([p["w"], round(r[0], 3), round(r[1], 3), round(r[2], 3)])
            else:
                res.append([p["w"], p["t0"], p["t1"], None])
    # huecos entre palabras y punto de corte (valle de energía), al fotograma
    huecos = []
    for a, c in zip(res, res[1:]):
        d, h = a[2], c[1]
        if h - d < 0.04:
            continue
        i0, i1 = int(d * 100), max(int(d * 100) + 1, int(h * 100))
        k = i0 + int(np.argmin(db[i0:i1]))
        huecos.append([round(d, 3), round(h, 3), round(round(k / 100 * FPS) / FPS, 3), round(float(db[k]), 1), a[0], c[0]])
    json.dump({"palabras": res, "huecos": huecos, "fps": FPS, "dur": round(dur, 3)},
              open(os.path.join(carpeta, "mapa_calor.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # SVG
    pxs = 220  # px por segundo
    W, H = int(dur * pxs) + 40, 230
    def col(c):
        if c is None: return "#888"
        c = max(0.0, min(1.0, (c - 0.3) / 0.6))  # 0.3 rojo … 0.9 verde
        return f"rgb({int(255 * (1 - c))},{int(200 * c + 40)},60)"
    e = np.clip((db + 60) / 60, 0, 1)
    pts = " ".join(f"{20 + i / 100 * pxs:.1f},{120 - e[i] * 90:.1f}" for i in range(0, len(e), 2))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Helvetica" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="#111"/>', f'<polyline points="{pts}" fill="none" stroke="#4aa3ff" stroke-width="1"/>']
    for t in range(int(dur) + 1):
        x = 20 + t * pxs
        s.append(f'<line x1="{x}" y1="20" x2="{x}" y2="{H}" stroke="#333"/><text x="{x + 2}" y="14" fill="#aaa">{t // 60}:{t % 60:02d}</text>')
    for i, (w, t0, t1, c) in enumerate(res):
        x0, x1 = 20 + t0 * pxs, 20 + t1 * pxs
        y = 140 + (i % 3) * 26
        s.append(f'<rect x="{x0:.1f}" y="{y}" width="{max(2, x1 - x0):.1f}" height="22" fill="{col(c)}" rx="3"/>')
        s.append(f'<text x="{x0 + 2:.1f}" y="{y + 15}" fill="#000">{w.replace("&", "&amp;").replace("<", "")} {"" if c is None else int(c * 100)}</text>')
    for d, h, k, v, a, c in huecos:
        x = 20 + k * pxs
        s.append(f'<line x1="{x:.1f}" y1="25" x2="{x:.1f}" y2="130" stroke="#ff0" stroke-dasharray="3,3" stroke-width="{2 if h - d > 0.3 else 1}"/>')
    s.append("</svg>")
    open(os.path.join(carpeta, "mapa_calor.svg"), "w", encoding="utf-8").write("\n".join(s))
    # resumen
    def tc(t):
        f = round(t * FPS); return f"{f // FPS // 60}:{f // FPS % 60:02d}:{f % FPS:02d}"
    L = [f"Mapa de calor · {os.path.basename(video)} · {dur:.2f} s · {len(res)} palabras", "",
         "Palabras de confianza baja (< 0.55) → revisar de oído; posible equivocación o error de Whisper:"]
    for w, t0, t1, c in res:
        if c is not None and c < 0.55:
            L.append(f"  {tc(t0)}  «{w}»  confianza {c:.2f}")
    L += ["", "Huecos > 0.25 s (desde → hasta · CORTE en el valle, al fotograma · energía):"]
    for d, h, k, v, a, c in huecos:
        if h - d > 0.25:
            L.append(f"  {tc(d)} → {tc(h)} ({h - d:.2f} s) · corte {tc(k)} · {v} dB · «{a}» | «{c}»")
    open(os.path.join(carpeta, "mapa_calor.txt"), "w", encoding="utf-8").write("\n".join(L))
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
