"""Transcribe un video/audio completo con el mismo motor del plugin GF Animaciones
(faster-whisper large-v3-turbo + alineado forzado MMS_FA, tiempos reales por palabra).

Uso (con el Python del plugin):
  C:/Users/wburi/AppData/Local/GF-Animaciones/env/Scripts/python.exe -I transcribir.py <video> <carpeta_salida> [max_palabras=3] [max_letras=18] [modo=auto]

Deja en <carpeta_salida>:
  transcripcion.txt          -> frases con [m:ss] (para leer y decidir cortes)
  SUBTITULOS_PALABRA.srt     -> una palabra por entrada (para Premiere / revisar tiempos)
  SUBTITULOS_BLOQUES.srt     -> bloques cortos como los arma el plugin
  transcripcion.json         -> bloques + palabras con t0/t1 (para el agente de cortes y el de montaje)
"""
import json, os, subprocess, sys

GF = os.path.join(os.environ["LOCALAPPDATA"], "GF-Animaciones")
TRANS = os.path.join(GF, "biblioteca", "ae", "plugin", "transcribir_ae.py")
FFPROBE = os.path.join(GF, "bin", "ffprobe.exe")


def ts(t, sep=","):
    h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int(round((s % 1) * 1000)):03d}"


def main():
    src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    maxp = sys.argv[3] if len(sys.argv) > 3 else "3"
    maxl = sys.argv[4] if len(sys.argv) > 4 else "18"
    modo = sys.argv[5] if len(sys.argv) > 5 else "auto"
    os.makedirs(out, exist_ok=True)
    dur = float(subprocess.check_output([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode().strip())
    js = os.path.join(out, "transcripcion.json")
    env = dict(os.environ, HF_HOME=os.path.join(GF, "hf"), HF_HUB_DISABLE_SYMLINKS_WARNING="1")
    subprocess.run([sys.executable, "-I", TRANS, src, "0", f"{dur:.3f}", js, maxp, maxl, "es", modo], check=True, env=env)
    if os.path.exists(js + ".error"):
        raise SystemExit("error: " + open(js + ".error", encoding="utf-8").read())
    raw = open(js, "rb").read()
    try:
        data = json.loads(raw.decode("utf-8"))
    except UnicodeDecodeError:   # el plugin escribe con la codificación de Windows (cp1252)
        data = json.loads(raw.decode("cp1252"))
    json.dump(data, open(js, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    bloques = data["bloques"]
    pal = [p for b in bloques for p in b["palabras"]]
    with open(os.path.join(out, "SUBTITULOS_PALABRA.srt"), "w", encoding="utf-8") as f:
        for i, p in enumerate(pal, 1):
            f.write(f"{i}\n{ts(p['t0'])} --> {ts(p['t1'])}\n{p['w']}\n\n")
    with open(os.path.join(out, "SUBTITULOS_BLOQUES.srt"), "w", encoding="utf-8") as f:
        for i, b in enumerate(bloques, 1):
            f.write(f"{i}\n{ts(b['t0'])} --> {ts(b['t1'])}\n{b['texto']}\n\n")
    # frases: se corta cuando hay puntuación final o una pausa > 0.6 s
    frases, cur = [], []
    for i, p in enumerate(pal):
        cur.append(p)
        nxt = pal[i + 1]["t0"] if i + 1 < len(pal) else None
        if p["w"].endswith((".", "?", "!")) or (nxt is not None and nxt - p["t1"] > 0.6):
            frases.append(cur); cur = []
    if cur: frases.append(cur)
    with open(os.path.join(out, "transcripcion.txt"), "w", encoding="utf-8") as f:
        for fr in frases:
            m, s = divmod(int(fr[0]["t0"]), 60)
            f.write(f"[{m}:{s:02d}] {' '.join(x['w'] for x in fr)}\n")
    for x in (js + ".ok",):
        if os.path.exists(x): os.remove(x)
    print(f"ok: {len(pal)} palabras, {len(bloques)} bloques, {len(frases)} frases -> {out}")


if __name__ == "__main__":
    main()
