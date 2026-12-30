"""Comprueba que palabras_v3.txt sale signo a signo de transcripcion_v3.txt con tabla_1624_v3.py, y cuenta las palabras según el apoyo de sus signos.
Uso: python3 -I analisis/contar_v3.py . [ver]"""
import re, sys, json
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabla_1624_v3 import V
R = Path(sys.argv[1])
def signos():
    o = []
    for l in (R/"resultados/transcripcion_v3.txt").read_text(encoding="utf-8").splitlines():
        k, t = l.split("\t"); s = [x for x in re.sub(r"#[^#]*(#|$)", " ", t).split() if x != "["]
        v = []
        for x in s:
            b = x.rstrip("?"); a, g, _ = V[b]
            if a.startswith("·"): v[-1][1] = v[-1][1][:-1] + a[1:]; v[-1][2] = max(v[-1][2], g); a = ""   # cambia la vocal final del signo anterior
            v.append([b, a if g else f"[{b}]", g or "-", x.endswith("?")])
        o.append((k, v))
    return o
def palabras():
    """(línea, palabra, peor grado, suplida, partida por el margen)"""
    W = dict(l.split("\t") for l in (R/"analisis/palabras_v3.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#")); out = []; cur = None
    for k, v in signos():
        cs = [(c, g, q) for b, a, g, q in v for c in ([a] if a.startswith("[") else a.replace(".", "·") if a == "V.E." else a)]
        t = W[k]; sigue = t.endswith("-"); t = t[:-1] if sigue else t; i = 0
        for n, p in enumerate(t.split(" ")):
            if cur is None: cur = [k, "", "A", False]
            for x in re.findall(r"<[^>]*>|\[[^\]]*\]|.", p):
                cur[1] += x
                if x[0] == "<": cur[3] = True; continue
                c, g, q = cs[i]; i += 1
                if c.replace("·", ".") != x: sys.exit(f"{k}: «{p}» pide {x!r} y la tabla da {c!r}")
                cur[2] = max(cur[2], g if g != "-" else "Z"); cur[3] |= q
            if n < len(t.split(" "))-1 or not sigue: out.append(tuple(cur)); cur = None
        if i != len(cs): sys.exit(f"{k}: sobran signos: {cs[i:]}")
    return out
if __name__ == "__main__":
    P = [p for p in palabras() if p[1] != "<...>"]; n = len(P)
    # Descuidos de quien cifró, que no se cuentan como seguros
    MAL = {"mostrato"}
    g = Counter("tapada o suplida" if p[3] else "sin leer" if p[2] == "Z" else "descuido" if p[1] in MAL else {"A": "A o B", "B": "A o B", "C": "C", "D": "D"}[p[2]] for p in P)
    S = Counter(x[2] for _, v in signos() for x in v)
    d = {"palabras": n, "por apoyo": dict(g), "seguras (A, B)": round(g["A o B"]/n, 4), "con C": round((g["A o B"]+g["C"])/n, 4), "signos por grado": dict(S), "signos": sum(S.values()),
         "suplidas del todo (no se cuentan)": sum(p[1] == "<...>" for p in palabras())}
    print(json.dumps(d, ensure_ascii=False, indent=1))
    if "ver" in sys.argv: print("\n".join(f"{p[0]} {p[1]} {p[2]}{' tapada' if p[3] else ''}" for p in P if p[2] in "CDZ" or p[3] or p[1] in MAL))
