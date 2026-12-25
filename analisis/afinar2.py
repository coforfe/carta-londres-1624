"""Edición: filas firmes y valores ya claros se fijan; el resto lo busca buscador_amplio. Solo líneas no reservadas.
Uso: python3 -I analisis/afinar2.py . <rondas> <búsquedas> signo=valor ..."""
import sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import buscador_amplio as ba, buscador_filas as bf, cifra_comun as cc, carta
R, ron, nb = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); fijo = dict(a.split("=", 1) for a in sys.argv[4:])
FIL = {"s_n": "l", "_l": "r", "_n": "d", "l_n": "t", "h_": "s", "fr_": "s", "x_r": "p", "t_": "m", "_d": "n", "z_": "g"}
S = [s for _, l in carta.lineas(R) for s in l]; ids = sorted(set(S)); x = cc.a_enteros(S)
inv0 = ba.inventario; ba.inventario = lambda pal, nword=0: inv0(pal, ncvc=150, nword=1000)
M = bf.preparar([w.replace("v", "u") for w in cc.palabras(R, 1) + cc.palabras(R, 2)]); num = M["num"]   # u y v, la misma letra
def firme(s):
    if s in fijo: return fijo[s]
    f = carta.fila_vocal(s); return FIL[f[0]] + f[1] if f and f[0] in FIL else None
sab = np.array([num[firme(s)] if firme(s) is not None else -1 for s in ids], np.int64)
nota, val = ba.buscar(x, M, 4321, nb, ron, sab); print([round(float(n), 3) for n in nota[:8]], (sab >= 0).sum(), "fijos de", len(ids))
C = collections.Counter(S); w = np.exp((nota - nota.max()) * len(x) / 12); T = {}
for i, s in enumerate(ids):
    v = collections.Counter()
    for a in range(nb): v[M["U"][val[a][i]] or "·"] += w[a]
    T[s] = [(u, round(float(p / w.sum()), 2)) for u, p in v.most_common(6)]
if __name__ == "__main__":
    for k, l in carta.lineas(R): print(k, " ".join(T[s][0][0] if sab[ids.index(s)] >= 0 else f"<{T[s][0][0]}>" for s in l))
    print("; ".join(f"{s}({C[s]}) " + " ".join(f"{u}{p}" for u, p in T[s]) for i, s in sorted(enumerate(ids), key=lambda t: -C[t[1]]) if sab[i] < 0))
