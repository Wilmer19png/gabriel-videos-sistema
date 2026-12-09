"""Volumen por frase de una toma (pico y RMS en dBFS) para igualar voces. Regla del editor: voz con picos entre −6 y −3 dB.
Uso: & "$env:LOCALAPPDATA\\GF-Animaciones\\env\\Scripts\\python.exe" -I volumen_frases.py <video> <carpeta_TOMA-N>
Escribe <carpeta>/volumen_frases.txt con: tiempo, pico dB, RMS dB, ganancia sugerida para llevar el pico a −4.5 dB, texto.
"""
import json, os, subprocess, sys
import numpy as np

os.environ["PATH"] = os.path.join(os.path.expandvars(r"%LOCALAPPDATA%\GF-Animaciones"), "bin") + os.pathsep + os.environ["PATH"]


def main(video, carpeta):
    raw = open(os.path.join(carpeta, "transcripcion.json"), "rb").read()
    try: data = json.loads(raw.decode("utf-8"))
    except UnicodeDecodeError: data = json.loads(raw.decode("cp1252"))
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "48000", "-f", "s16le", "-"],
                                       capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
    # frases: palabras unidas hasta signo final o pausa > 0.6 s
    pal = [p for b in data["bloques"] for p in b["palabras"]]
    frases, cur = [], []
    for i, p in enumerate(pal):
        cur.append(p)
        sig = pal[i + 1] if i + 1 < len(pal) else None
        if not sig or p["w"][-1:] in ".?!" or sig["t0"] - p["t1"] > 0.6:
            frases.append(cur); cur = []
    db = lambda x: 20 * np.log10(max(x, 1e-9))
    L = ["Volumen por frase (dBFS) · objetivo: picos entre −6 y −3 dB", ""]
    for f in frases:
        a, b = f[0]["t0"], f[-1]["t1"]
        s = pcm[int(a * 48000): int(b * 48000)]
        if len(s) == 0: continue
        pk, rms = db(np.max(np.abs(s))), db(np.sqrt(np.mean(s ** 2)))
        txt = " ".join(p["w"] for p in f)
        L.append(f"{int(a // 60)}:{a % 60:05.2f}  pico {pk:6.1f}  rms {rms:6.1f}  ganancia {-4.5 - pk:+5.1f} dB  {txt}")
    open(os.path.join(carpeta, "volumen_frases.txt"), "w", encoding="utf-8").write("\n".join(L))
    sys.stdout.reconfigure(encoding="utf-8"); print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
