"""Repite las pruebas en una copia temporal y compara con lo publicado. No escribe en el proyecto. Uso: python3 -I analisis/repetir.py . 1 2 3 4"""
import shutil, subprocess, sys, tempfile
from pathlib import Path
R = Path(sys.argv[1]).resolve(); bien = True
P = {"1": ("prueba_clave1622.py", ["prueba_clave1622_comprobar.json"]), "2": ("prueba_filas.py", ["prueba_filas_a.json", "prueba_filas_b.json"]), "3": ("prueba_reserva.py", ["prueba_reserva_comprobar.json"]), "4": ("prueba_secciones.py", ["prueba_secciones_comprobar.json"])}
with tempfile.TemporaryDirectory(prefix="carta1624_") as t:
    T = Path(t); shutil.copytree(R / "analisis", T / "analisis", ignore=shutil.ignore_patterns("__pycache__")); shutil.copytree(R / "resultados", T / "resultados"); (T / "datos").symlink_to(R / "datos")
    for n in sys.argv[2:]:
        guion, salidas = P[n]
        for s in salidas: (T / "resultados" / s).unlink()
        r = subprocess.run([sys.executable, "-I", f"analisis/{guion}", ".", "comprobar"], cwd=T, capture_output=True, text=True)
        for s in salidas:
            igual = (T / "resultados" / s).exists() and (T / "resultados" / s).read_bytes() == (R / "resultados" / s).read_bytes(); bien &= igual
            print(f"Prueba {n}: {s} {'idéntico' if igual else 'DISTINTO'}")
        if r.returncode: print(r.stderr[-800:])
sys.exit(0 if bien else 1)
