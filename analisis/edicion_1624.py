"""Escribe lectura_carta_1624.md: clave, sistema y lectura línea a línea. Tabla v3 = la cerrada (tabla_1624.py) más lo visto después; usa la transcripción v2.
Uso: python3 -I analisis/edicion_1624.py ."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta, tabla_1624 as tb
R = Path(sys.argv[1])
NUEVOS = {"96": ("cu", "sigue la serie 92 ca, 94 ci, 95 co; da «escusar»"), "99": ("is", "sigue la serie 97 as, 98 es; da «visto»"), "18": ("i", "está entre 16, 17 y 19, que son «i»; da «conclui…»"),
          "14": ("e", "da «en pintar» y «en engañarles»"), "209": ("lo", "da «a los mayores…» y «aguardar a los…»"), "f^": ("n", "es una «f» (n) con un rasgo; da «al fin»"), "tur": ("ar", "da «aguardar»; una sola vez"), "95^": ("cot", "es 95 (co) con una t encima; da «Cottin…»"),
          "31": ("u", "va entre 30 = u y 32 = q; da «q·u·e» y «nos a·u·ría»"), "_xo_": ("libertad", "encaja en sus tres sitios: «la … de las plumas con que se atreven», «estuviésemos con la … que», «a … se le haze contra su natural»"),
          "y": ("que", "encaja bien en cuatro de sus cinco sitios, por ejemplo «casi … le va», «sé yo … le ve», «antes … a»"), "274": ("que", "da «empleado en … que h[a] menester» y «aguardar … a los … les convenga»; lo menos seguro de la lista")}
DUDOSOS = {s for s in tb.SUELTOS if s in "7 15 17 32 84 xa 37^ 228 288 73 40~ e 71 61 xe fa C G".split()}
val = lambda s: NUEVOS[s][0] if s in NUEVOS else tb.valor(s)
todo = {**dict(carta.lineas(R, v=2)), **dict(carta.lineas(R, reserva=True, v=2))}
C = Counter(s for l in todo.values() for s in l); n = sum(C.values()); leidos = sum(c for s, c in C.items() if val(s))
o = ["# Primera lectura de la carta cifrada de Carlos Coloma (Londres, 2 de julio de 1624)", "", "**Español** · [English](lectura_carta_1624.en.md)", "", "Biblioteca Nacional de España, Mss/9373, ff. 235-236v (CC BY 4.0). Generado por `analisis/edicion_1624.py`; no corregir a mano.", "",
     "Segunda edición, con la transcripción repasada en las fotos por el mismo lector (`analisis/repaso_v2.md`). Falta una lectura independiente y la revisión por una persona experta.", "", "## Qué sistema usa", "",
     "Es una **cifra silábica**: cada signo vale por una letra, una sílaba o una palabra. Tiene tres piezas:", "",
     "1. **Sílabas escritas, por filas.** «san» no se lee «san»: se cambian las consonantes y **la vocal se conserva**. Así, san, sen, sin, son, sun valen la, le, li, lo, lu.",
     "2. **Números bajos y letras sueltas**, para letras y sílabas. Las vocales y las letras más usadas tienen varios signos. Los números van en parte por orden: 6-8 = a, 9-11 = e, 16-19 = i, 92-96 = ca, (ce), ci, co, cu, 97-99 = as, es, is.",
     "3. **Números de tres cifras**, para palabras o trozos de palabra (220 = otro). Casi todos siguen sin leer.", "", "No es la clave que Coloma usaba en 1622: el sistema se parece, los valores son otros.", "", "## La clave", "", "### Sílabas escritas", "",
     "| Se escribe | Se lee | Veces |", "|:---:|:---:|:---:|"]
fam = Counter()
for s, c in C.items():
    f = carta.fila_vocal(s)
    if f and s not in tb.SUELTOS and s not in NUEVOS and f[0] in tb.FILAS: fam[f[0]] += c
o += [f"| {k.replace('c_r', 'c_r / ç_r').replace('_', '·')} | {tb.FILAS[k]}· | {c} |" for k, c in sorted(fam.items(), key=lambda t: (-t[1], t[0]))]
o += ["", "El punto es la vocal, que no cambia.", "", "### Signos sueltos", "", "| Se lee | Signos |", "|:---:|:---|"]
inv = {}
for s in list(tb.SUELTOS) + list(NUEVOS):
    if s in C: inv.setdefault(val(s), []).append(s + ("?" if s in DUDOSOS or s in NUEVOS else ""))
o += [f"| {v.replace('u', 'u / v') if v == 'u' else v} | {', '.join(sorted(l))} |" for v, l in sorted(inv.items(), key=lambda t: (len(t[0]), t[0]))]
o += ["", "«?» = probable o conjetura: aparece pocas veces o se ha visto después de cerrar la tabla.", "", "Añadidos después de la comprobación, con su motivo:", ""] + [f"- {s} = {v}: {m}." for s, (v, m) in NUEVOS.items()]
falta = sorted((s for s in C if not val(s)), key=lambda s: (-C[s], s))
o += ["", f"Sin leer: {len(falta)} signos distintos, {n - leidos} de los {n} de la carta: {', '.join(f'{s} ({C[s]})' if C[s] > 1 else s for s in falta)}.", "", "## Lo que ya se entiende", "",
     "En ortografía actual y con puntuación añadida. «[…]» es lo que no se lee; las letras entre [ ] están completadas o enmendadas; «(?)», lo dudoso. El sentido general es **inferido**; las líneas van al lado para comprobarlo.", "",
     "| Líneas | Lectura |", "|:---:|:---|",
     "| 235r.6-8 | «…si descargara su conciencia en pintar estas cosas, que (?) son, y en pedir venganza…» |",
     "| 235r.12 a 235v.1 | «…y es cosa [que] se admira ver la libertad (?) de las plumas con [que] se atreven a usar tan alto…» |",
     "| 235v.2-5 | «…fiados en las […] ni [h]asta ahora han concluido, ni por v[en]tura conclui[rán] […] su[b]sidios…» |",
     "| 235v.6-8 | «…se ha dado; este (?) si llaman clero, no llega a dos mi[ll]ones, no medio…» |",
     "| 235v.9-11 | «…que a nosotros […] estuviésemos con la libertad (?) que […]s…» |",
     "| 235v.12-13 | «…pasar por alto la […] qu[e] nos ha dado su temeridad…» |",
     "| 235v.18-20 | «…me confieso por más apto para ser empleado en […] que (?) h[a] (?) menester…» |",
     "| 235v.20-22* | «…[j]uzgar si […] o no […], si al fin se ha de […] escusar…» |",
     "| 235v.23-26* | «…aguardar que (?) a los […]s les co[n]venga […] engañarles por la ma[no], ya que […] los vemos sin [e]llos, sin medios para defenderse…» |",
     "| 235v.27-30* | «…la […] intención se ha mostra[d]o […], antes que (?) a […] libertad (?) se le h[a]ce contra su natural incli[nación]…» |",
     "| 236r.1-5 | «…los más peligrosos, y su […] no (?) privado nos [h]a[b]ría (?) de animar a nosotros para […] que (?) la pusilanimidad […], y en […]s la ingratitud y atrevimien[t]o…» |",
     "| 236r.6-8 | «…sobre esta, no (?) otr[a]s materias, nos dijo pocos días ha […] don [F]rancis Cottin[g]ton (?)» |",
     "| 236v.1-5 | (en claro: «tan ruin compañía como la mía,») «que […]ría y hablarles en tan diferente lenguaje, no serles [mol]esto mi conversación, que lo [h]an publicado y lo publican;» (sigue en claro: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas…») |", "",
     "El último pasaje enlaza sin corte con el texto en claro de antes y de después.", "",
     "## Lectura línea a línea", "",
      "Entre corchetes, el signo que no se lee. «·» separa signos. Las líneas con asterisco son las diez reservadas.", "", "| Línea | Lectura |", "|:---:|:---|"]
orden = lambda k: (["235r", "235v", "236r", "236v"].index(k.split(".")[0]), int(k.split(".")[1]))
o += [f"| {k}{'*' if k in carta.RESERVA else ''} | {'·'.join(val(s) or '[' + s.replace('_', '') + ']' for s in todo[k])} |" for k in sorted(todo, key=orden)]
(R / "lectura_carta_1624.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print(f"signos {n}, leídos {leidos} ({leidos/n:.1%}); distintos {len(C)}, sin leer {len(falta)}")
