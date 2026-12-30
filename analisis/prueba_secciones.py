"""Prueba 4. ¿Las palabras que pide el sentido empiezan por la letra que toca en la tabla de la época?
En la cifra real de 1624-25 (K8 de Brice Dudout, sacada de cartas de Santa Cruz con su descifrado) las palabras con signo propio van por secciones alfabéticas.
Tres lectores que no conocen la tabla ni las secciones proponen palabras para los huecos de la carta; aquí se mira si la inicial cae en la sección del signo.
Uso: python3 -I analisis/prueba_secciones.py . calibrar | comprobar   Semilla 20281004."""
import sys, json, random
from pathlib import Path
R, fase = Path(sys.argv[1]), sys.argv[2]; SEED = 20281004
# Palabras de K8 (Cyphersolver, targets/santacruz1624/dudout/key.tsv, CC BY 4.0) y de Craig Vander Galien (125, 129, 140, 205, 220, 67_, 73_), en ortografía actual
SERIES = {"tres cifras": "100 diligencia,102 daño,105 despacho,106 despues,112 duque,116 duque,120 duque,123 dinero,125 dicho,129 duque,133 embajador,135 enemigo,138 efecto,139 era,140 ello,148 estado,204 mente,205 mismo,207 napoles,210 negocio,212 nueva,213 navio,215 necesario,220 otro,221 orden,223 ocasion,226 paz,228 persona,229 para,232 puerto,234 proposito,252 posible,253 poder,254 principe,255 platica,256 piamonte,258 particular,259 pues,270 cuanto,271 cual,272 cualquiera,274 cuando,283 republica,295 reino",
 "subrayados": "56 saboya,59 suceso,62 socorro,63 siempre,64 servicio,66 seguridad,67 secreto,68 secretario,69 satisfaccion,71 tanto,73 tiempo,76 tambien,79 trato,88 vos,92 villa",
 "dos cifras": "40 fuerza,63 general,64 gobernador,65 gente,68 genova,71 guerra"}
S = {k: [(int(x.split()[0]), x.split()[1]) for x in v.split(",")] for k, v in SERIES.items()}
def vecinos(serie, n, quitar=False):
    """Iniciales de la palabra anterior y la siguiente de la serie."""
    a = [w for m, w in S[serie] if m < n]; d = [w for m, w in S[serie] if m > n]
    return {w[0] for w in a[-1:] + d[:1]}
# Huecos: signo -> iniciales que admite su sección. Las series con sílaba (fl-, h-, y-, da-) salen de sus vecinas en K8.
HUECOS = {"288": vecinos("tres cifras", 288), "209": vecinos("tres cifras", 209), "275": vecinos("tres cifras", 275), "145": vecinos("tres cifras", 145), "108": vecinos("tres cifras", 108),
 "_60_": vecinos("subrayados", 60), "_74_": vecinos("subrayados", 74), "60~": vecinos("dos cifras", 60),
 "fle": {"l"}, "hol": {"c"}, "hun": {"c"}, "yul": {"h", "g"}, "da": {"c"}}   # flu libertad; hel compañia, hin confianza; yel galera, yil hombre; dal conveniente
HUECOS["275"] |= {"r"}
if fase == "calibrar":
    r = {k: [sum(w[0] in vecinos(k, n) for n, w in v), len(v)] for k, v in S.items()}
    rng = random.Random(SEED); az = []
    for _ in range(2000):
        t = 0
        for k, v in S.items():
            ws = [w for _, w in v]; rng.shuffle(ws); t += sum(ws[i][0] in {x[0] for x in ws[max(0, i-1):i] + ws[i+1:i+2]} for i in range(len(ws)))
        az.append(t)
    d = {"palabras conocidas cuya inicial coincide con la de un vecino": r, "total": [sum(a for a, _ in r.values()), sum(b for _, b in r.values())], "con las palabras barajadas, media y máximo": [round(sum(az)/len(az), 1), max(az)], "secciones de los huecos": {k: "".join(sorted(v)) for k, v in HUECOS.items()}}
else:
    d = {"lectores": {}}; tot = 0; props = []
    for i in (1, 2, 3):
        L = json.loads((R/f"resultados/prueba_secciones_lector{i}.json").read_text(encoding="utf-8")); f = {}
        for h, ini in HUECOS.items():
            c = [x.lower().replace("í", "i").replace("é", "e").replace("á", "a").replace("ó", "o").replace("ú", "u") for x in L.get(h, [])]
            f[h] = {"propone": c, "primera": bool(c) and c[0][0] in ini, "alguna": any(x[0] in ini for x in c)}; props.append((i, h, c))
        d["lectores"][i] = f
    def cuenta(H): return sum(bool(c) and c[0][0] in H[h] for _, h, c in props), sum(any(x[0] in H[h] for x in c) for _, h, c in props)
    d["aciertos (primera, alguna)"] = cuenta(HUECOS); d["de"] = len(props); rng = random.Random(SEED); ks = sorted(HUECOS); az = []
    for _ in range(20000):
        v = [HUECOS[k] for k in ks]; rng.shuffle(v); az.append(cuenta(dict(zip(ks, v))))
    for j, n in ((0, "primera"), (1, "alguna")):
        o = d["aciertos (primera, alguna)"][j]; d[f"secciones barajadas, {n}"] = {"media": round(sum(a[j] for a in az)/len(az), 2), "máximo": max(a[j] for a in az), "p": (1+sum(a[j] >= o for a in az))/(1+len(az))}
p = R/f"resultados/prueba_secciones_{fase}.json"
with open(p, "x", encoding="utf-8") as fh: json.dump(d, fh, ensure_ascii=False, indent=1)
print(json.dumps(d, ensure_ascii=False, indent=1))
