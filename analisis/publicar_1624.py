"""Escribe el apartado de la clave en los dos README (entre las marcas <!-- clave -->) y la lectura en inglés. No corregir a mano lo generado.
Uso: python3 -I analisis/publicar_1624.py ."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import edicion_1624 as ed, tabla_1624 as tb, carta
R = Path(sys.argv[1]); C, val = ed.C, ed.val
def dudoso(s): return s in ed.DUDOSOS or s in ed.NUEVOS
def filas():
    usados = {}
    for s in C:
        f = carta.fila_vocal(s)
        if f and s not in tb.SUELTOS and s not in ed.NUEVOS and f[0] in tb.FILAS: usados.setdefault(f[0], {})[f[1]] = s
    o = []
    for k in sorted(usados, key=lambda k: (tb.FILAS[k], k)):
        o.append("| " + " · ".join(f"`{x}`" for x in [usados[k][v] for v in "aeiou" if v in usados[k]]) + " | " + " · ".join(tb.FILAS[k] + v for v in "aeiou" if v in usados[k]) + f" | {sum(C[s] for s in usados[k].values())} |")
    return o
def sueltos(largo):
    inv = {}
    for s in C:
        if s in tb.SUELTOS or s in ed.NUEVOS: inv.setdefault(val(s), []).append((s.strip("_0123456789^~:+-\"") != "", len(s), s))
    return [f"| **{'u / v' if v == 'u' else v}** | " + " · ".join(f"`{s}`" + ("?" if dudoso(s) else "") for _, _, s in sorted(l)) + " |" for v, l in sorted(inv.items()) if (len(v) == 1) == (largo == 1)]
n = sum(C.values()); firmes = sum(c for s, c in C.items() if val(s) and not dudoso(s)); leidos = sum(c for s, c in C.items() if val(s)); falta = [s for s in C if not val(s)]
lista = ", ".join(f"`{s}`" for s in sorted(falta, key=lambda s: (-C[s], s)))
def clave(es):
    t = (lambda a, b: a if es else b); pc = lambda x: (f"{x/n:.0%}".replace("%", " %") if es else f"{x/n:.0%}")
    ej = t("docs/img/clave_sin_medios.jpg", "docs/img/clave_sin_medios.jpg")
    return "\n".join([
     t("## La clave y el sistema de cifrado", "## The key and the cipher system"), "",
     t("**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual, de las que usaban las embajadas españolas. Cada signo representa una letra, una sílaba o una palabra. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras con signo propio.",
       "**What system it is.** A manual **syllabic cipher with homophones and a nomenclator**, of the kind Spanish embassies used. Each sign stands for a letter, a syllable or a word. *Homophones* means that the commonest letters have several signs, to hide their frequency. The *nomenclator* is the list of words with a sign of their own."), "",
     t("**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita en ninguna parte: está **reconstruida** a partir de la propia carta.",
       "**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down anywhere: it is **reconstructed** from the letter itself."), "",
     t(f"![Línea de la carta con el valor de cada signo debajo: «sin medios para defenderse y no»]({ej})", f"![Line of the letter with the value of each sign below: \"sin medios para defenderse y no\"]({ej})"), "",
     t("*Folio 235v, línea 26: «sin medios para defenderse, y no…». Es una de las diez líneas reservadas para comprobar la clave. En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*",
       "*Folio 235v, line 26: \"sin medios para defenderse, y no…\" (without means to defend themselves, and not…). It is one of the ten lines set aside to check the key. In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*"), "",
     t("**1. Sílabas: otras consonantes, la misma vocal.** Se escribe una sílaba y se lee otra con la misma vocal: `san, sen, sin, son, sun` son *la, le, li, lo, lu*. No hemos visto un orden alfabético en las consonantes. Solo se ponen las que salen en la carta.",
       "**1. Syllables: other consonants, same vowel.** One syllable is written and another with the same vowel is read: `san, sen, sin, son, sun` are *la, le, li, lo, lu*. We have seen no alphabetical order in the consonants. Only those that occur in the letter are listed."), "",
     t("| Se escribe | Se lee | Veces |", "| Written | Read | Times |"), "|:---:|:---:|:---:|", *filas(), "",
     t("**2. Letras sueltas.** Los números bajos van en parte por orden: 6 a 8 son *a*; 9 a 11, *e*; 12 y 13, *d*; 16 a 19, *i*; 30 y 31, *u*.", "**2. Single letters.** The low numbers run partly in order: 6 to 8 are *a*; 9 to 11, *e*; 12 and 13, *d*; 16 to 19, *i*; 30 and 31, *u*."), "",
     t("| Letra | Signos |", "| Letter | Signs |"), "|:---:|:---:|", *sueltos(1), "",
     t("**3. Sílabas y palabras con signo propio.** También aquí hay orden: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*.", "**3. Syllables and words with a sign of their own.** Here too there is some order: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*."), "",
     t("| Se lee | Signos |", "| Read | Signs |"), "|:---:|:---:|", *sueltos(2), "",
     t("Cómo se escriben aquí los signos: `_xo_`, subrayado; `^`, un rasgo en forma de t encima; `~`, tilde encima; `:`, dos puntos detrás; `+`, con raya; `-`, raya en el palo. «?» marca los valores probables o conjeturas.",
       "How the signs are written here: `_xo_`, underlined; `^`, a t-shaped stroke above; `~`, a tilde above; `:`, two dots after; `+`, with a bar; `-`, a bar across the stem. \"?\" marks probable values and conjectures."), "",
     t(f"**4. Sin leer.** {len(falta)} signos distintos, casi todos con una sola aparición; muchos serán palabras enteras: {lista}.", f"**4. Unread.** {len(falta)} different signs, nearly all of which occur once; many are probably whole words: {lista}."), "",
     t(f"**Cuánta seguridad hay.** De {n} signos, el {pc(firmes)} tiene un valor firme y otro {pc(leidos-firmes)}, uno probable o una conjetura. Queda sin leer el {pc(n-leidos)}. La clave se cerró sin mirar diez líneas y funcionó en ellas (prueba 3). Los doce valores añadidos después, entre ellos *libertad* y dos de los *que*, no están cubiertos por esa prueba.",
       f"**How secure it is.** Of {n} signs, {pc(firmes)} have a firm value and another {pc(leidos-firmes)} a probable one or a conjecture. {pc(n-leidos)} remain unread. The key was closed without looking at ten lines, and it worked on them (test 3). The twelve values added later, among them *libertad* and two of the signs for *que*, are not covered by that test."), "",
     t("**Cómo se encontró.** La [clave de Coloma de 1622](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), reconstruida en parte por Brice Dudout, no sirve para esta carta (prueba 1). La idea de las filas de sílabas venía de [la carta de Ronquillo de 1687](https://github.com/coforfe/carta-londres-1687). Se probó aquí y funcionó (prueba 2).",
       "**How it was found.** [Coloma's key of 1622](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), partly reconstructed by Brice Dudout, does not work for this letter (test 1). The idea of rows of syllables came from [Ronquillo's letter of 1687](https://github.com/coforfe/carta-londres-1687). It was tried here and worked (test 2)."), ""])
FRAG = [("235r.6-8", "…if he were to unburden his conscience in painting these things, that (?) are, and in asking for vengeance…"), ("235r.12 – 235v.1", "…and it is a thing [that] one marvels at, to see the liberty (?) of the pens with [which] they dare to use so high…"),
 ("235v.2-5", "…trusting in the […] nor until now have they concluded, nor perchance will they conclu[de] […] subsidies…"), ("235v.6-8", "…has been given; this (?), if they call clergy, does not reach two mi[ll]ions, not a half…"),
 ("235v.9-11", "…that we […] should be with the liberty (?) that […]…"), ("235v.12-13", "…to pass over the […] that their temerity has given us…"), ("235v.18-20", "…I confess myself better suited to be employed in […] that (?) there is (?) need…"),
 ("235v.20-22*", "…to [j]udge whether […] or not […], if in the end it is to be […] avoided…"), ("235v.23-26*", "…to wait for (?) it to suit the […] […] to deceive them beforeha[nd], since […] we see them without them, without means to defend themselves…"),
 ("235v.27-30*", "…the […] intention has been shown […], before (?) […] liberty (?) is done to him/them against their natural incli[nation]…"), ("236r.1-5", "…the most dangerous, and his […] not (?) favourite ought (?) to encourage us to […] that (?) pusillanimity […], and in […] ingratitude and insolence…"),
 ("236r.6-8", "…on this, not (?) other matters, don [F]rancis Cottin[g]ton (?) told us a few days ago […]"), ("236v.1-5", "(in clear: \"such poor company as mine,\") \"that […] and to speak to them in so different a language, my conversation not being irksome (?) to them, for they have published it and publish it;\" (then in clear: \"in truth they have never heard flattery from me, but plain truths…\")")]
def frag(es):
    if es:
        L = (R / "lectura_carta_1624.md").read_text(encoding="utf-8").split("| Líneas | Lectura |")[1].split("\n\n")[0]; F = [re.match(r"\| (.+?) \| (.+) \|$", l).groups() for l in L.splitlines() if l.startswith("| 23")]
        return F
    return FRAG
ES = frag(True); assert len(ES) == len(FRAG)
def tabla(es): return "\n".join((["| Líneas | Español | Inglés |"] if es else ["| Lines | Spanish | English |"]) + ["|:---:|:---|:---|"] + [f"| {a if es else a.replace(' a ', ' – ')} | {b} | {d} |" for (a, b), (_, d) in zip(ES, FRAG)])
for f, es in (("README.es.md", True), ("README.md", False)):
    p = R / f; t = p.read_text(encoding="utf-8")
    for m, x in (("clave", clave(es)), ("fragmentos", tabla(es) + "\n")):
        assert t.count(f"<!-- {m} -->") == 1 and t.count(f"<!-- /{m} -->") == 1
        a, b = t.split(f"<!-- {m} -->"); t = a + f"<!-- {m} -->\n" + x + f"\n<!-- /{m} -->" + b.split(f"<!-- /{m} -->")[1]
    p.write_text(t, encoding="utf-8")
lin = (R / "lectura_carta_1624.md").read_text(encoding="utf-8").split("| Línea | Lectura |")[1]
(R / "lectura_carta_1624.en.md").write_text("\n".join(["# First reading of Carlos Coloma's enciphered letter (London, 2 July 1624)", "", "**English** · [Español](lectura_carta_1624.md)", "",
 "Biblioteca Nacional de España, Mss/9373, ff. 235-236v (CC BY 4.0). Generated by `analisis/publicar_1624.py`; do not edit by hand.", "",
 "Second edition: the transcription was rechecked against the photographs by the same reader (`analisis/repaso_v2.md`). An independent reading and review by an expert are still missing (NOT VERIFIED).", "",
 "## What can be understood so far", "", "Modern spelling, with punctuation added. \"[…]\" is what is not read; letters in [ ] are completed or amended; \"(?)\", what is doubtful. The general sense is **inferred**; the translation is literal and as broken as the Spanish. An asterisk marks the ten lines set aside for test 3.", "", tabla(False), "",
 "The last passage joins without a break the text in clear before and after it.", "", clave(False), "## Line by line (Spanish)", "", "In square brackets, the sign that is not read. \"·\" separates signs. An asterisk marks the ten lines set aside.", "", "| Line | Reading |" + lin]), encoding="utf-8")
print("firmes", firmes, "leídos", leidos, "sin leer", len(falta), "añadidos", len(ed.NUEVOS))
