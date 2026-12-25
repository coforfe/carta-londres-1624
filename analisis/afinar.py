"""Afina los signos sueltos con las filas de la prueba 2: más rondas, más palabras y todo el Quijote como modelo. No es una prueba: es edición sobre las líneas no reservadas.
Uso: python3 -I analisis/afinar.py . <nombre> <rondas> <búsquedas> [signo=valor ...]   (los valores dados se fijan)"""
import sys, json, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import buscador_amplio as ba, buscador_filas as bf, cifra_comun as cc, carta, prueba_filas as pf
R, nom, ron, nb = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); fijo = dict(a.split("=") for a in sys.argv[5:])
S = [s for _, l in carta.lineas(R) for s in l]; ids = sorted(set(S)); x = cc.a_enteros(S)
inv0 = ba.inventario; ba.inventario = lambda pal, nword=0: inv0(pal, ncvc=120, nword=700)
M = bf.preparar(cc.palabras(R, 1) + cc.palabras(R, 2)); rep, nombres = pf.filas_de(ids)
nota, val, fil, _ = bf.buscar(x, M, [777 + a for a in range(nb)], [rep] * nb, False, ron)
o = np.argsort(-nota, kind="stable"); print([round(float(n), 3) for n in nota[o]])
C = collections.Counter(S); w = np.exp((nota - nota.max()) * len(x) / 12)
T = {}
for i, s in enumerate(ids):
    v = collections.Counter()
    for a in range(nb): v[M["U"][val[a][i]] or "·"] += w[a]
    T[s] = [(u, round(float(p / w.sum()), 2)) for u, p in v.most_common(4)]
json.dump(T, open(R / f"resultados/afinar_{nom}.json", "w"), ensure_ascii=False, indent=0)
for k, l in carta.lineas(R): print(k, " ".join(T[s][0][0] for s in l))
print("; ".join(f"{s}({C[s]}) " + " ".join(f"{u}{p}" for u, p in T[s]) for s in sorted(ids, key=lambda s: -C[s]) if not carta.fila_vocal(s)))
