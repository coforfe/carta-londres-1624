"""Prueba 3: ¿la tabla cerrada da castellano en las diez líneas que no se usaron?
Uso: python3 -I analisis/prueba_reserva.py . calibrar | comprobar      (solo «comprobar» abre la reserva)
Nota: probabilidad media, por signo leído, según el modelo de castellano; lo no leído corta el texto.
Conserva = (nota en la reserva - media barajando) / (nota en lo ya usado - media barajando). Barajar = repartir los mismos valores: consonantes entre filas y valores entre sueltos."""
import sys, json, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import buscador_amplio as ba, buscador_filas as bf, cifra_comun as cc, carta, tabla_1624 as tb
R, SEED, NB = Path(sys.argv[1]), 20281003, 2000
M = bf.preparar([w.replace("v", "u") for w in cc.palabras(R, 2)]); U = M["num"]
def trozos(valores):
    out, t = [], []
    for v in valores + [None]:
        if v is None:
            if t: out.append(t)
            t = []
        else: t.append(v)
    return out
def nota(valores):
    s, n = 0.0, 0
    for t in trozos(valores):
        i = np.array([U.get(v.replace("v", "u"), U["otro"]) for v in t]); s += ba.total(np.arange(len(i)), i, np.zeros(len(U)+1, np.int64), np.zeros(len(U)+1, np.int64), M["P"], M["lon"], M["cod"], ba.POT); n += len(i)
    return s / n
def lector(rng=None):
    F, S = dict(tb.FILAS), dict(tb.SUELTOS)
    if rng is not None:
        F = dict(zip(F, rng.permutation(list(F.values())))); S = dict(zip(S, rng.permutation(list(S.values()))))
    def leer(s):
        if s in S: return str(S[s])
        m = re.fullmatch(r"([a-zç]*)([aeiou])([a-z]*)", s); c = F.get(m[1].replace("ç", "c") + "_" + m[3]) if m else None
        return None if c is None else str(c) + m[2]
    return leer
def medir(usado, nuevo):
    rng = np.random.default_rng(SEED); L = lector(); azar = [lector(rng) for _ in range(NB)]
    nu, nn = nota([L(s) for s in usado]), nota([L(s) for s in nuevo])
    bu = np.mean([nota([l(s) for s in usado]) for l in azar[:200]]); bn = np.array([nota([l(s) for s in nuevo]) for l in azar])
    return dict(signos=len(nuevo), leidos=round(np.mean([L(s) is not None for s in nuevo]), 3), nota_usado=round(nu, 3), nota_nuevo=round(nn, 3), azar_media=round(float(bn.mean()), 3), azar_mejor=round(float(bn.max()), 3),
                conserva=round(float((nn - bn.mean()) / (nu - bu)), 3), p=(1 + int((bn >= nn).sum())) / (NB + 1))
usado = [s for _, l in carta.lineas(R) for s in l]
if sys.argv[2] == "calibrar":
    r = {"tabla_en_tramos_ya_usados": [], "tabla_equivocada_en_los_mismos": []}; n = 154; g = np.random.default_rng(SEED + 1)
    for i in range(0, len(usado) - n + 1, 111):
        nuevo = usado[i:i+n]; L = lector(); mal = [lector(g) for _ in range(20)]
        base = np.mean([nota([lector(g)(s) for s in nuevo]) for _ in range(100)]); dif = nota([L(s) for s in usado]) - np.mean([nota([lector(g)(s) for s in usado]) for _ in range(40)])
        r["tabla_en_tramos_ya_usados"].append(round(float((nota([L(s) for s in nuevo]) - base) / dif), 2)); r["tabla_equivocada_en_los_mismos"].append(round(float(max((nota([l(s) for s in nuevo]) - base) / dif for l in mal)), 2))
    r["leidos_en_lo_usado"] = round(np.mean([tb.valor(s) is not None for s in usado]), 3)
    (R / "resultados/prueba_reserva_calibrar.json").write_text(json.dumps(r, ensure_ascii=False, indent=1)); print(r)
else:
    p = R / "resultados/prueba_reserva_comprobar.json"; assert not p.exists() and (R / "resultados/prueba_reserva_prediccion.json").exists()
    res = carta.lineas(R, reserva=True); d = medir(usado, [s for _, l in res for s in l]); d["lectura"] = {k: " ".join(tb.valor(s) or f"[{s}]" for s in l) for k, l in res}
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(json.dumps(d, ensure_ascii=False, indent=1))
