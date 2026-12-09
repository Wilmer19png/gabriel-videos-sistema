"""Crea un índice nombre_de_archivo -> ruta de todo Gabriel Videos + recursos del plugin GF.
Sirve para reenlazar en After/Premiere material que viene con rutas de otro ordenador.
Uso: python indice_archivos.py <salida.json>
"""
import json, os, sys

ROOTS = [r"D:\BANCO DE PROYECTOS\21 Studios Workstation\Gabriel Videos",
         os.path.expandvars(r"%LOCALAPPDATA%\GF-Animaciones\recursos")]
idx = {}
for r in ROOTS:
    for d, _, fs in os.walk(r):
        if "autom" in d or "Auto-Save" in d:
            continue
        for f in fs:
            if f.startswith("._"):
                continue
            idx.setdefault(f.lower(), os.path.join(d, f).replace(os.sep, "/"))
json.dump(idx, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False)
print(len(idx), "archivos")
