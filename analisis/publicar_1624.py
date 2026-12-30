"""Escribe la lectura (español e inglés) y, en los dos README, la clave y los pasajes (entre las marcas <!-- clave --> y <!-- fragmentos -->).
Sale de transcripcion_v3.txt, tabla_1624_v3.py y palabras_v3.txt. No corregir a mano lo generado. Uso: python3 -I analisis/publicar_1624.py ."""
import re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import carta, tabla_1624 as tb
from tabla_1624_v3 import V
from contar_v3 import signos, palabras
R = Path(sys.argv[1]); S = signos(); C = Counter(x[0] for _, v in S for x in v); N = sum(C.values()); G = Counter(); [G.update({V[s][1] or "-": c}) for s, c in C.items()]
P = [p for p in palabras() if p[1] != "<...>"]; nP = len(P); MAL = {"mostrato"}
tap = sum(p[3] for p in P); seg = sum(not p[3] and p[2] in "AB" and p[1] not in MAL for p in P); inf = sum(not p[3] and p[2] == "C" for p in P); con = sum(not p[3] and p[2] == "D" for p in P); sin = nP-tap-seg-inf-con
M = {"C": "*", "D": "?"}; m = lambda s: M.get(V[s][1], "")
pc = lambda x, es: f"{100*x:.1f}".replace(".", "," if es else ".") + (" %" if es else "%")
# ---- pasajes en ortografía actual: (líneas, español, inglés)
F = [
 ("235r.1-4", "(en claro: «…en que ha de pasar a Cales») «con la poca seguridad que puede sospecharse (?) de la malicia de esta gente y de la insolencia de los holandeses, de que no se han visto pequeñas señales» (en claro: «Dios le pase…»)",
  "(in clear: \"…in which he is to cross to Cales\") \"with the scant safety that may be suspected (?) from the malice of these people and from the insolence of the Dutch, of which no small signs have been seen\" (in clear: \"May God see him across…\")"),
 ("235r.5-11", "«que, aunque fuera menos irritado de lo que va, creo que descargara su conciencia en pintar estas cosas como son y en pedir venganza de un trato tan bárbaro y tan indigno, que tiene ofendidos hasta a nuestros mayores enemigos,",
  "\"who, even if he were leaving less angry than he is, would, I believe, unburden his conscience by painting these things as they are and by asking for vengeance for treatment so barbarous and so unworthy that it has offended even our greatest enemies,"),
 ("235r.11 a 235v.1", "como lo podrá Vuestra Excelencia* ver en esa relación* del incógnito. Y es cosa que admira ver la flaqueza (?) de las plumas con que se atreven a volar tan alto y a ofender al mayor rey del […]",
  "as Your Excellency* will be able to see in that account* by the unknown man. And it is a wonder to see the weakness (?) of the feathers with which they dare to fly so high and to offend the greatest king of the […]"),
 ("235v.2-8", "[…] fiados en las ligas*, que ni hasta ahora han concluido ni por v[en]tura concluirán*, y en […] t[re]s subsidios, que con todos sus a[dhe]rentes, y con lo que ha dado este que llaman clero, no llega a dos mi[ll]ones y medio de escudos*, […] ya […]",
  "[…] trusting in the leagues*, which they have not concluded until now nor perhaps ever will*, and in […] th[re]e subsidies, which with all that g[oe]s with them, and with what this so-called clergy has given, do not reach two and a half mi[ll]ion escudos*, […] now […]"),
 ("235v.9-15", "poder obrar* cosa de consideración* este año; como [si] a nosotros, aunque estuviésemos con la flaqueza (?) que ellos, se nos hubi[es]e de pasar por alto la ocasión qu[e] nos ha dado su temeridad, y la ve[nta]ja que lleva el que acomete, aun [en]tre personas iguales en ánimo y e[n] fuerzas.",
  "to be able to do* anything of consequence* this year; as [if] we, even were we as weak (?) as they are, should let slip the opportunity tha[t] their rashness has given us, and the adv[anta]ge that he who attacks has, even [be]tween persons equal in spirit and i[n] strength."),
 ("235v.16-21", "No quiera* Dios que yo lleve sobre [h]ombros el peso de aconsejar una guerra, que cierto me confieso por más apto para ser empleado en ella, cuando [sea] menester, que para juzgar si conviene o no conviene;",
  "God forbid* that I should bear on my shoulders the weight of advising a war, for indeed I confess myself fitter to be employed in it, when need [be], than to judge whether it is advisable or not;"),
 ("235v.21-26", "pero, si al fin no se ha de [poder] excusar, ¿qué conveniencia* hay* más [en] aguardar* cuando a nuestros enemigos les co[n]venga, que en ganarles por la ma[no] y acometellos cuando los vemos sin fuerzas, sin medios para defenderse?",
  "but, if in the end it [can]not be avoided, what more advantage* is there* [in] waiting* until it su[i]ts our enemies than in forest[all]ing them and attacking them while we see them without strength, without means to defend themselves?"),
 ("235v.26 a 236r.5", "Y no [es] ta[l] la buena (?) intención que ha mostrado este rey para dejarle e[n] paz; antes, la misma flaqueza (?) que le h[a]ce, contra su natural inclinación*, [se]guir los consejos peligrosos de su hijo* y privado nos habría de animar a nosotros para castigar* en él la pusilanimidad ofensiva y en ellos la ingratitud y atrevimiento.»",
  "And the good (?) intention that this king has shown is not su[ch] that he should be left i[n] peace; rather, the very weakness (?) that m[a]kes him, against his natural inclination*, [fo]llow the dangerous counsels of his son* and of his favourite ought to encourage us to punish* in him the offensive faint-heartedness, and in them the ingratitude and insolence.\""),
 ("236r.6-8", "«de lo que sobre esta y otras materias nos dijo* pocos días ha don Francisco Cotinton (?)»", "\"of what don Francis Cottington (?) told* us a few days ago on this and other matters\""),
 ("236v.1-5", "(en claro: «…que no tan ruin compañía como la mía,») «que forzosamente (?) [h]abría de hablarles en tan diferente* lenguaje, y serles de […] [g]usto mi conversación, como lo [h]an publicado y lo publican;» (en claro: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas y apuradas…»)",
  "(in clear: \"…than such poor company as mine,\") \"who would necessarily (?) have to speak to them in so different* a language, and my conversation be to them of […] [p]leasure, as they have published and publish it;\" (in clear: \"in truth they have never heard flattery from me, but plain and proven truths…\")"),
]
def tabla(es): return "\n".join([("| Líneas | Español | Inglés |" if es else "| Lines | Spanish | English |"), "|:---:|:---|:---|"] + [f"| {a if es else a.replace(' a ', ' to ')} | {b} | {c} |" for a, b, c in F])
# ---- clave
def esfila(s):
    f = carta.fila_vocal(s); return f if f and f[0] in tb.FILAS and V[s][0] == tb.FILAS[f[0]]+f[1] else None
filas = {}
for s in C:
    f = esfila(s)
    if f: filas.setdefault(f[0], {})[f[1]] = s
MARCADOS = [s for s in C if s not in ("4+",) and (re.search(r"[:ø^]|oo$", s) and V[s][1] and s != "108:" or s in ("I", "t+"))]
resto = [s for s in C if not esfila(s) and s not in MARCADOS and V[s][1]]
letras = [s for s in resto if len(V[s][0]) == 1]; silabas = [s for s in resto if len(V[s][0]) == 2 or V[s][0] in ("que",)]; voces = [s for s in resto if s not in letras and s not in silabas]
def agrupa(L):
    inv = {}
    for s in L: inv.setdefault({"u": "u / v", "i": "i / y"}.get(V[s][0], V[s][0]), []).append(s)
    return [f"| **{v}** | " + " · ".join(f"`{s}`{m(s)}" for s in sorted(l, key=lambda s: (-C[s], s))) + " |" for v, l in sorted(inv.items())]
k8 = [s for s in voces if V[s][1] == "A"]; nuestras = [s for s in voces if V[s][1] != "A"]
apoyo = lambda s: V[s][2].replace("K8 ", "") if V[s][2].startswith("K8") else "V. G."
EN = {"209": "\"a nuestros mayores enemigos\", \"a nuestros enemigos\"; section N (207 Nápoles, 210 negocio)", "220": "\"nosotros\", twice", "275": "\"al mayor rei\", \"este rei\"; between 274 quando and 283 república", "hun": "\"los consejos peligrosos\"; hel compañía, hin confianza",
 "145": "\"dos millones i medio de escudos\"; between 140 ello and 148 estado", "211": "\"inclinacion\"; between 210 negocio and 212 nueua", "288": "same phrase as 84; between 283 república and 295 reino", "84": "\"como lo podra V.E. uer en esa relacion\"; the same phrase stands in clear on f. 236r",
 "fle": "\"fiados en las ligas\"; flu libertad", "hol": "\"cosa de consideracion\"; hel compañía, hin confianza", "yul": "\"de su hijo i priuado\"; yel galera, yil ombre", "_xo_": "fits its three places; it cannot be \"libertad\", which is flu in K8", "_60_": "\"puede sospecharse\"; section S (59 suceso, 62 socorro)"}
MC = [("rasgo con lazo encima, `^`", "a looped stroke above, `^`", "dobla el signo", "doubles the sign", "`f^` nn · `37^` ss · `95^` coco"),
 ("dos puntos detrás, `:`", "two dots after, `:`", "cambia la vocal final", "changes the final vowel", "`220:` otra · `139:` ero · `140:` ella · `205:` misma · `hun:` conseja · `yil:` ombro · `da:` castiga* · `gos:` buena? · `60~:` forzosa?"),
 ("trazo detrás, `I`", "a stroke after, `I`", "la vocal final pasa a «e»", "the final vowel becomes \"e\"", "`glu I` come («acomete», «acometellos»)"),
 ("cruz detrás, `t+`", "a cross after, `t+`", "la vocal final pasa a «i»*", "the final vowel becomes \"i\"*", "`fra t+ 139` qui-era («quiera»)"),
 ("dos círculos encima, `oo`", "two circles above, `oo`", "dobla el signo*", "doubles the sign*", "`6oo` aa («conviniencia ay»)"),
 ("óvalo cruzado encima, `ø`", "a crossed oval above, `ø`", "anula el signo", "cancels the sign", "`78ø` · `9ø`")]
usadas = set(MARCADOS); assert {x for r in MC for x in re.findall(r"[^\s`]+", " ".join(re.findall(r"`([^`]+)`", r[4])))} >= usadas, usadas
CY = "https://github.com/dbourdeau/cyphersolver"
def clave(es):
    t = lambda a, b: a if es else b
    falta = sorted((s for s in C if not V[s][1]), key=str); ligas = f"[K8]({CY}/tree/main/targets/santacruz1624/dudout)", f"[V. G.]({CY}/tree/main/targets/santacruz1624/vandergalien)"
    o = [t("## La clave y el sistema de cifrado", "## The key and the cipher system"), "",
     t("**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual. Cada signo vale por una letra, una sílaba o una palabra. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras con signo propio.",
       "**What system it is.** A manual **syllabic cipher with homophones and a nomenclator**. Each sign stands for a letter, a syllable or a word. *Homophones* means that the commonest letters have several signs, to hide their frequency. The *nomenclator* is the list of words with a sign of their own."), "",
     t(f"**De quién es la clave.** Es la **cifra real de Felipe IV de 1624-1625**. Brice Dudout reconstruyó su tabla ({ligas[0]}) con veinte cartas de los papeles de Santa Cruz que conservan el descifrado de la época, y Craig Vander Galien sacó otra, aparte, de dos de esas cartas ({ligas[1]}). [Andrew Sabo]({CY}/issues/4449) vio que esta carta usa la misma. Aquí la clave se había reconstruido antes solo con la carta, y tres de cada cuatro valores comunes coinciden (75 de 88 según Sabo).",
       f"**Whose key it is.** It is the **royal cipher of Philip IV of 1624-1625**. Brice Dudout reconstructed its table ({ligas[0]}) from twenty letters of the Santa Cruz papers that keep their decipherment of the time, and Craig Vander Galien made another, separately, from two of those letters ({ligas[1]}). [Andrew Sabo]({CY}/issues/4449) saw that this letter uses the same one. Here the key had earlier been reconstructed from the letter alone, and more than eight in ten of the shared values agree (75 of 88 by Sabo's count).").replace("tres de cada cuatro", "más de ocho de cada diez"), "",
     t("![Línea de la carta con el valor de cada signo debajo: «sin medios para defenderse y no»](docs/img/clave_sin_medios.jpg)", "![Line of the letter with the value of each sign below: \"sin medios para defenderse y no\"](docs/img/clave_sin_medios.jpg)"), "",
     t("*Folio 235v, línea 26: «sin medios para defenderse y no…». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*",
       "*Folio 235v, line 26: \"sin medios para defenderse y no…\" (without means to defend themselves, and not…). In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*"), "",
     t("Solo se ponen los signos que salen en la carta. Sin marca, valor firme; `*`, visto en un solo sitio, pero con otro apoyo; `?`, conjetura.", "Only the signs that occur in the letter are listed. No mark, a firm value; `*`, seen in one place only, but with other support; `?`, a conjecture."), "",
     t("**1. Sílabas por filas: otras consonantes, la misma vocal.** `san, sen, sin, son, sun` son *la, le, li, lo, lu*.", "**1. Syllables in rows: other consonants, the same vowel.** `san, sen, sin, son, sun` are *la, le, li, lo, lu*."), "",
     t("| Se escribe | Se lee | Veces |", "| Written | Read | Times |"), "|:---:|:---:|:---:|"]
    for k in sorted(filas, key=lambda k: tb.FILAS[k]):
        u = filas[k]; vs = [v for v in "aeiou" if v in u]; o.append("| " + " · ".join(f"`{u[v]}`" for v in vs) + " | " + " · ".join(tb.FILAS[k]+v for v in vs) + f" | {sum(C[u[v]] for v in vs)} |")
    o += ["", t("**2. Letras sueltas.**", "**2. Single letters.**"), "", t("| Letra | Signos |", "| Letter | Signs |"), "|:---:|:---:|", *agrupa(letras), "",
     t("**3. Otras sílabas.** Los números van en parte por orden: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*. Hay tres signos para *que*.", "**3. Other syllables.** The numbers run partly in order: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*. There are three signs for *que*."), "",
     t("| Se lee | Signos |", "| Read | Signs |"), "|:---:|:---:|", *agrupa(silabas), "",
     t("**4. Palabras con signo propio.** Van por orden alfabético en cada serie: 135 *enemigo*, 204 *mente*, 209 *nuestro*, 223 *ocasión*, 253 *poder*, 274 *cuando* (con q), 288 *relación*.", "**4. Words with a sign of their own.** Each series is in alphabetical order: 135 *enemigo*, 204 *mente*, 209 *nuestro*, 223 *ocasión*, 253 *poder*, 274 *quando*, 288 *relación*."), "",
     t("*Atestiguadas en las cartas de Santa Cruz.* El apoyo dice en cuántas de las apariciones con descifrado de la época tiene K8 ese valor; «V. G.», que viene de la tabla de Vander Galien.", "*Attested in the Santa Cruz letters.* The support says in how many of the occurrences with a decipherment of the time K8 has that value; \"V. G.\", that it comes from Vander Galien's table."), "",
     t("| Signo | Se lee | Apoyo |", "| Sign | Read | Support |"), "|:---:|:---:|:---:|", *[f"| `{s}` | {V[s][0]} | {apoyo(s)} |" for s in sorted(k8, key=lambda s: V[s][0])], "",
     t("*Deducidas aquí,* por el sentido y por el sitio que ocupan en el orden alfabético (prueba 4).", "*Deduced here,* from the sense and from their place in the alphabetical order (test 4)."), "",
     t("| Signo | Se lee | Por qué |", "| Sign | Read | Why |"), "|:---:|:---:|:---|", *[f"| `{s}` | {V[s][0]}{m(s)} | {V[s][2] if es else EN[s]} |" for s in sorted(nuestras, key=lambda s: V[s][0].lower())], "",
     t("**5. Marcas que cambian el signo.** La del óvalo y el trazo de «era» y «ere» están en las cartas de Santa Cruz; «otra», con los dos puntos, también. Las demás se han visto aquí.", "**5. Marks that change the sign.** The oval and the stroke of \"era\" and \"ere\" are in the Santa Cruz letters; so is \"otra\", with the two dots. The others were seen here."), "",
     t("| Marca | Qué hace | Ejemplos |", "| Mark | What it does | Examples |"), "|:---:|:---:|:---|", *[f"| {t(a, b)} | {t(c, d)} | {e} |" for a, b, c, d, e in MC], "",
     t("Los signos se escriben aquí así: `_xo_`, subrayado; `~`, tilde encima; `4+`, con raya; `q-`, raya en el palo.", "The signs are written here as follows: `_xo_`, underlined; `~`, a tilde above; `4+`, with a bar; `q-`, a bar across the stem."), "",
     t(f"**6. Sin leer.** {len(falta)} signos, una vez cada uno: ", f"**6. Unread.** {len(falta)} signs, once each: ") + ", ".join(f"`{s}`" for s in falta) + t(". Del `25` falta una cifra que tapa el margen.", ". The `25` lacks a figure hidden by the margin."), "",
     t(f"**Cuánta seguridad hay.** De {N} signos, {G['A']} tienen un valor atestiguado en las cartas de Santa Cruz, y {G['B']}, uno deducido aquí y visto en varios sitios o por una regla. Quedan {G['C']} vistos en un solo sitio, {G['D']} conjeturas y {G['-']} sin leer.",
       f"**How secure it is.** Of {N} signs, {G['A']} have a value attested in the Santa Cruz letters, and {G['B']} one deduced here and seen in several places or through a rule. That leaves {G['C']} seen in one place only, {G['D']} conjectures and {G['-']} unread."), ""]
    return "\n".join(o)
def cuenta(es):
    t = lambda a, b: a if es else b
    return "\n".join([t("| Palabras | Cuántas | Parte |", "| Words | How many | Share |"), "|:---:|:---:|:---:|"] + [f"| {a} | {n} | {pc(n/nP, es)} |" for a, n in ((t("Seguras: todos sus signos son firmes", "Sure: all their signs are firm"), seg), (t("Con un signo visto en un solo sitio", "With a sign seen in one place only"), inf), (t("Con una conjetura", "With a conjecture"), con), (t("Con letras tapadas por el margen o que faltan", "With letters hidden by the margin or missing"), tap), (t("Con un signo sin leer o un descuido", "With an unread sign or a slip"), sin), (t("**Total**", "**Total**"), nP))])
AV = lambda es: ("Ortografía actual, con puntuación añadida. «[…]» es lo que no se lee; las letras entre [ ] las tapa el margen o faltan en la cifra; «(?)», conjetura; el asterisco, una palabra que depende de un signo visto en un solo sitio. Lectura de un modelo de Claude, sin revisión experta." if es else
 "Modern spelling, with punctuation added. \"[…]\" is what is not read; letters in [ ] are hidden by the margin or missing in the cipher; \"(?)\", a conjecture; an asterisk, a word that depends on a sign seen in one place only. The translation is literal. Reading by a Claude model, without expert review.")
for f, es in (("README.es.md", True), ("README.md", False)):
    p = R/f; t = p.read_text(encoding="utf-8")
    for k, x in (("clave", clave(es)), ("fragmentos", AV(es) + "\n\n" + tabla(es) + "\n\n" + cuenta(es) + "\n")):
        assert t.count(f"<!-- {k} -->") == 1 and t.count(f"<!-- /{k} -->") == 1
        a, b = t.split(f"<!-- {k} -->"); t = a + f"<!-- {k} -->\n" + x + f"\n<!-- /{k} -->" + b.split(f"<!-- /{k} -->")[1]
    p.write_text(t, encoding="utf-8")
W = dict(l.split("\t") for l in (R/"analisis/palabras_v3.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
def lineas(es):
    o = ["| Línea | Palabras | Signo a signo |" if es else "| Line | Words | Sign by sign |", "|:---:|:---|:---|"]
    for k, v in S: o.append(f"| {k} | {W[k].replace('<...>', '[…]').replace('<', '[').replace('>', ']')} | " + "·".join((a or "∅") + m(b) for b, a, g, q in v) + " |")
    return "\n".join(o)
for f, es in (("lectura_carta_1624.md", True), ("lectura_carta_1624.en.md", False)):
    t = lambda a, b: a if es else b
    (R/f).write_text("\n".join([t("# Lectura de la carta cifrada de Carlos Coloma (Londres, 2 de julio de 1624)", "# Reading of Carlos Coloma's enciphered letter (London, 2 July 1624)"), "", t("**Español** · [English](lectura_carta_1624.en.md)", "**English** · [Español](lectura_carta_1624.md)"), "",
     t("Biblioteca Nacional de España, Mss/9373, ff. 235-236v (CC BY 4.0). Generado por `analisis/publicar_1624.py`; no corregir a mano.", "Biblioteca Nacional de España, Mss/9373, ff. 235-236v (CC BY 4.0). Generated by `analisis/publicar_1624.py`; do not edit by hand."), "",
     t("Tercera edición (30 de diciembre de 2026), con la [transcripción v3](resultados/transcripcion_v3.txt), repasada en las fotos por el mismo lector ([cambios](analisis/repaso_v3.md)). Faltan una lectura independiente y la revisión por una persona experta (NO VERIFICADO).",
       "Third edition (30 December 2026), with [transcription v3](resultados/transcripcion_v3.txt), rechecked against the photographs by the same reader ([changes, in Spanish](analisis/repaso_v3.md)). An independent reading and review by an expert are still missing (NOT VERIFIED)."), "",
     t("## Qué dice", "## What it says"), "", AV(es), "", tabla(es), "", cuenta(es), "", clave(es), t("## Línea a línea", "## Line by line"), "",
     t("La ortografía es la de la cifra: *u* y *v* son la misma letra, y lo que falta va entre [ ]. En la tercera columna, el valor de cada signo; «∅» es un signo anulado.", "The spelling is that of the cipher: *u* and *v* are the same letter, and what is missing is in [ ]. In the third column, the value of each sign; \"∅\" is a cancelled sign."), "", lineas(es), ""]), encoding="utf-8")
print("palabras", nP, "seguras", seg, "C", inf, "D", con, "margen", tap, "sin leer o descuido", sin, "| signos", dict(G))
