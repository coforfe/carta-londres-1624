# The London letter of 1624: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1841](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1624).

> **Status: the enciphered part reads almost continuously.** Of 371 words, 317 are sure (85.4%). The rest depend on a rare sign or on letters hidden by the margin, and are marked. The key is Philip IV's royal cipher of 1624-1625. It still needs to be reviewed by a human expert. [The line-by-line reading is here](lectura_carta_1624.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What can be understood](#what-can-be-understood-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026, with the table of the time, a recheck of the photograph and test 4.*

On 2 July 1624 the Spanish ambassador in London, Carlos Coloma, wrote to the Count-Duke of Olivares. Much of the letter is in the cipher writing that embassies used. It is kept at the Biblioteca Nacional de España (Mss/9373, ff. 235-236v). In the enciphered part he advises getting ahead of England and attacking it while it is without strength.

Before our own reading of 25 December we have found none; archives have not been searched. On the 27th, [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449) improved it greatly by recognising the key. This edition builds on that one.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to that seventeenth-century text.

![A page of the letter: three lines in Spanish and, below them, inside a red box, the first lines of syllables and numbers](docs/img/de_claro_a_cifra.jpg)

*Folio 235r. The box marks the first three lines in cipher, just after "…for Sanlúcar, in which he is to cross to Cales". Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the mark added.*

### What we know

- **There are 863 cipher signs in 57 lines**, of 173 different kinds: syllables, numbers and single letters.
- **The key is Philip IV's royal cipher of 1624-1625.** Brice Dudout had reconstructed its table from twenty Santa Cruz letters that keep their decipherment of the time. Andrew Sabo saw that this letter uses the same one. Of the 863 signs, 746 have a value attested in those letters.
- **The key we had worked out here from the letter alone was on the right track.** It worked on the ten lines set aside (test 3), and 75 of the 88 shared values agree with the table of the time. The other 13 do not, and the most troublesome errors were there: three signs for *que*, which we read as *se*, *si* and *sa*.
- **The marks change the sign.** The photograph shows that a looped stroke above doubles it, and that two dots after it change its final vowel: *consejo* becomes *conseja*.
- **The words that the sense asks for fall in their place in the alphabetical order.** Three readers who did not know the table proposed words for thirteen signs; they match the letter that belongs there 17 times out of 39, against about 5 by chance (test 4).
- **The signature is Coloma's.** "Don Carlos Colom…" can be read at the end of f. 236v; the margin cuts off the last letter.

### What it says (inferred)

- He complains of the treatment they have received and of the "plumas" (feathers, or pens) that offend "the greatest king".
- He thinks England cannot do much that year: its leagues are not concluded, and the subsidies do not reach two and a half million escudos.
- He advises not letting the opportunity pass: whoever attacks has the advantage, and it is best to forestall them while they are "without strength, without means to defend themselves".
- He says that "this king" follows, against his inclination, "the dangerous counsels of his son and favourite". They would be James I, Prince Charles and the Duke of Buckingham.

### What we do not know

- **What five signs stand for**; each occurs once.
- **Whether the 21 values marked `*` or `?` are right**, among them *flaqueza* (weakness), which occurs three times, and *liga* (league) or *hijo* (son).
- **What the missing letters said,** nearly all of them hidden by the margin of f. 235v. We have supplied them from the sense in 28 words, which are not counted as sure.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of [the London letter of 1687](https://github.com/coforfe/carta-londres-1687), the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the [Libro Mudo of the Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), with the same method: controls, predictions written before looking, and the provenance of every external file.

<!-- contexto -->
## Historical context and people

**Why it was written.** The plan to marry the Prince of Wales to the Infanta María had failed in 1623. In the spring of 1624 Parliament voted money for a war, and King James I declared the treaties with Spain broken.

**What was worrying them.** War seemed near, and the Spanish ambassadors lived amid hostility, at odds with the favourite, the Duke of Buckingham. The cipher adds up the subsidies, criticises the King for following “the dangerous counsels of his son and favourite” and proposes forestalling them. That the son and the favourite are Prince Charles and Buckingham is inferred.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg"><img src="docs/img/retratos/1624_carlos_coloma.jpg" width="110" alt="Portrait of Carlos Coloma"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Carlos_Coloma">Carlos Coloma</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg"><img src="docs/img/retratos/1624_olivares.jpg" width="110" alt="Portrait of The Count-Duke of Olivares"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Gaspar_de_Guzm%C3%A1n,_Count-Duke_of_Olivares">The Count-Duke of Olivares</a></b><br>recipient</sub></td>
</tr>
</table>

- *Writer:* **[Carlos Coloma](https://en.wikipedia.org/wiki/Carlos_Coloma)**, soldier and ambassador; his signature is at the end.
- *Recipient:* the **[Count-Duke of Olivares](https://en.wikipedia.org/wiki/Gaspar_de_Guzm%C3%A1n,_Count-Duke_of_Olivares)**, Philip IV's chief minister.
- *Mentioned:* the **[Marquis of la Hinojosa](https://en.wikipedia.org/wiki/Juan_de_Mendoza,_Marquis_de_la_Hinojosa)**, who had just left London; **[James I](https://en.wikipedia.org/wiki/James_VI_and_I)** of England, “this king”; his son **[Charles](https://en.wikipedia.org/wiki/Charles_I_of_England)**, Prince of Wales, and the favourite, the **[Duke of Buckingham](https://en.wikipedia.org/wiki/George_Villiers,_1st_Duke_of_Buckingham)** (inferred); and **[Francis Cottington](https://en.wikipedia.org/wiki/Francis_Cottington,_1st_Baron_Cottington)**, an English diplomat who knew Spain well (in the cipher, “don Francisco Cotinton”, with one doubtful sign).

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Carlos Coloma:** engraving by Paulus Pontius after Van Dyck, before 1658. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg)
- **The Count-Duke of Olivares:** Diego Velázquez, 1638. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg)

</details>

<!-- /contexto -->

## What can be understood, in Spanish and English

<!-- fragmentos -->
Modern spelling, with punctuation added. "[…]" is what is not read; letters in [ ] are hidden by the margin or missing in the cipher; "(?)", a conjecture; an asterisk, a word that depends on a sign seen in one place only. The translation is literal. Reading by a Claude model, without expert review.

| Lines | Spanish | English |
|:---:|:---|:---|
| 235r.1-4 | (en claro: «…en que ha de pasar a Cales») «con la poca seguridad que puede sospecharse (?) de la malicia de esta gente y de la insolencia de los holandeses, de que no se han visto pequeñas señales» (en claro: «Dios le pase…») | (in clear: "…in which he is to cross to Cales") "with the scant safety that may be suspected (?) from the malice of these people and from the insolence of the Dutch, of which no small signs have been seen" (in clear: "May God see him across…") |
| 235r.5-11 | «que, aunque fuera menos irritado de lo que va, creo que descargara su conciencia en pintar estas cosas como son y en pedir venganza de un trato tan bárbaro y tan indigno, que tiene ofendidos hasta a nuestros mayores enemigos, | "who, even if he were leaving less angry than he is, would, I believe, unburden his conscience by painting these things as they are and by asking for vengeance for treatment so barbarous and so unworthy that it has offended even our greatest enemies, |
| 235r.11 to 235v.1 | como lo podrá Vuestra Excelencia* ver en esa relación* del incógnito. Y es cosa que admira ver la flaqueza (?) de las plumas con que se atreven a volar tan alto y a ofender al mayor rey del […] | as Your Excellency* will be able to see in that account* by the unknown man. And it is a wonder to see the weakness (?) of the feathers with which they dare to fly so high and to offend the greatest king of the […] |
| 235v.2-8 | […] fiados en las ligas*, que ni hasta ahora han concluido ni por v[en]tura concluirán*, y en […] t[re]s subsidios, que con todos sus a[dhe]rentes, y con lo que ha dado este que llaman clero, no llega a dos mi[ll]ones y medio de escudos*, […] ya […] | […] trusting in the leagues*, which they have not concluded until now nor perhaps ever will*, and in […] th[re]e subsidies, which with all that g[oe]s with them, and with what this so-called clergy has given, do not reach two and a half mi[ll]ion escudos*, […] now […] |
| 235v.9-15 | poder obrar* cosa de consideración* este año; como [si] a nosotros, aunque estuviésemos con la flaqueza (?) que ellos, se nos hubi[es]e de pasar por alto la ocasión qu[e] nos ha dado su temeridad, y la ve[nta]ja que lleva el que acomete, aun [en]tre personas iguales en ánimo y e[n] fuerzas. | to be able to do* anything of consequence* this year; as [if] we, even were we as weak (?) as they are, should let slip the opportunity tha[t] their rashness has given us, and the adv[anta]ge that he who attacks has, even [be]tween persons equal in spirit and i[n] strength. |
| 235v.16-21 | No quiera* Dios que yo lleve sobre [h]ombros el peso de aconsejar una guerra, que cierto me confieso por más apto para ser empleado en ella, cuando [sea] menester, que para juzgar si conviene o no conviene; | God forbid* that I should bear on my shoulders the weight of advising a war, for indeed I confess myself fitter to be employed in it, when need [be], than to judge whether it is advisable or not; |
| 235v.21-26 | pero, si al fin no se ha de [poder] excusar, ¿qué conveniencia* hay* más [en] aguardar* cuando a nuestros enemigos les co[n]venga, que en ganarles por la ma[no] y acometellos cuando los vemos sin fuerzas, sin medios para defenderse? | but, if in the end it [can]not be avoided, what more advantage* is there* [in] waiting* until it su[i]ts our enemies than in forest[all]ing them and attacking them while we see them without strength, without means to defend themselves? |
| 235v.26 to 236r.5 | Y no [es] ta[l] la buena (?) intención que ha mostrado este rey para dejarle e[n] paz; antes, la misma flaqueza (?) que le h[a]ce, contra su natural inclinación*, [se]guir los consejos peligrosos de su hijo* y privado nos habría de animar a nosotros para castigar* en él la pusilanimidad ofensiva y en ellos la ingratitud y atrevimiento.» | And the good (?) intention that this king has shown is not su[ch] that he should be left i[n] peace; rather, the very weakness (?) that m[a]kes him, against his natural inclination*, [fo]llow the dangerous counsels of his son* and of his favourite ought to encourage us to punish* in him the offensive faint-heartedness, and in them the ingratitude and insolence." |
| 236r.6-8 | «de lo que sobre esta y otras materias nos dijo* pocos días ha don Francisco Cotinton (?)» | "of what don Francis Cottington (?) told* us a few days ago on this and other matters" |
| 236v.1-5 | (en claro: «…que no tan ruin compañía como la mía,») «que forzosamente (?) [h]abría de hablarles en tan diferente* lenguaje, y serles de […] [g]usto mi conversación, como lo [h]an publicado y lo publican;» (en claro: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas y apuradas…») | (in clear: "…than such poor company as mine,") "who would necessarily (?) have to speak to them in so different* a language, and my conversation be to them of […] [p]leasure, as they have published and publish it;" (in clear: "in truth they have never heard flattery from me, but plain and proven truths…") |

| Words | How many | Share |
|:---:|:---:|:---:|
| Sure: all their signs are firm | 317 | 85.4% |
| With a sign seen in one place only | 15 | 4.0% |
| With a conjecture | 8 | 2.2% |
| With letters hidden by the margin or missing | 28 | 7.5% |
| With an unread sign or a slip | 3 | 0.8% |
| **Total** | 371 | 100.0% |

<!-- /fragmentos -->

Every line, sign by sign: [in English](lectura_carta_1624.en.md) · [in Spanish](lectura_carta_1624.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A manual **syllabic cipher with homophones and a nomenclator**. Each sign stands for a letter, a syllable or a word. *Homophones* means that the commonest letters have several signs, to hide their frequency. The *nomenclator* is the list of words with a sign of their own.

**Whose key it is.** It is the **royal cipher of Philip IV of 1624-1625**. Brice Dudout reconstructed its table ([K8](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/dudout)) from twenty letters of the Santa Cruz papers that keep their decipherment of the time, and Craig Vander Galien made another, separately, from two of those letters ([V. G.](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/vandergalien)). [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449) saw that this letter uses the same one. Here the key had earlier been reconstructed from the letter alone, and more than eight in ten of the shared values agree (75 of 88 by Sabo's count).

![Line of the letter with the value of each sign below: "sin medios para defenderse y no"](docs/img/clave_sin_medios.jpg)

*Folio 235v, line 26: "sin medios para defenderse y no…" (without means to defend themselves, and not…). In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*

Only the signs that occur in the letter are listed. No mark, a firm value; `*`, seen in one place only, but with other support; `?`, a conjecture.

**1. Syllables in rows: other consonants, the same vowel.** `san, sen, sin, son, sun` are *la, le, li, lo, lu*.

| Written | Read | Times |
|:---:|:---:|:---:|
| `an` · `en` · `in` · `on` | da · de · di · do | 31 |
| `cer` · `cir` · `çur` | fe · fi · fu | 8 |
| `za` · `ze` · `zo` · `zu` | ga · ge · go · gu | 12 |
| `san` · `sen` · `sin` · `son` · `sun` | la · le · li · lo · lu | 40 |
| `ta` · `te` · `ti` · `to` | ma · me · mi · mo | 20 |
| `ad` · `ed` · `id` · `od` | na · ne · ni · no | 22 |
| `xar` · `xer` · `xir` · `xor` · `xur` | pa · pe · pi · po · pu | 22 |
| `al` · `el` · `il` · `ol` | ra · re · ri · ro | 37 |
| `ha` · `he` · `hi` · `ho` · `hu` | sa · se · si · so · su | 33 |
| `lan` · `len` · `lin` · `lon` · `lun` | ta · te · ti · to · tu | 37 |

**2. Single letters.**

| Letter | Signs |
|:---:|:---:|
| **a** | `8` · `6` · `D` · `7` |
| **b** | `p-` · `C` |
| **c** | `q-` · `G` |
| **d** | `12` · `13` |
| **e** | `9` · `10` · `11` · `14` |
| **f** | `a` |
| **g** | `ę` |
| **h** | `7+` · `15` |
| **i / y** | `16` · `29` · `27` · `19` · `17` · `18` |
| **j** | `9-` · `fa`* |
| **l** | `v` · `y` |
| **m** | `70` |
| **n** | `f` · `z` |
| **o** | `50` · `24` · `61` · `60`* |
| **p** | `XX` |
| **q** | `32` · `xa` |
| **r** | `36` · `xo` |
| **s** | `37` · `xu` |
| **t** | `75` · `xi`? |
| **u / v** | `62` · `20` · `30` · `31` |
| **x** | `38` |
| **z** | `52` · `73` |

**3. Other syllables.** The numbers run partly in order: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*. There are three signs for *que*.

| Read | Signs |
|:---:|:---:|
| **al** | `xe` |
| **ar** | `tur`* |
| **as** | `97` |
| **ca** | `92` |
| **ci** | `94` |
| **co** | `95` |
| **cu** | `96` |
| **de** | `4+` · `A` |
| **el** | `_xi_` |
| **es** | `98` |
| **fe** | `ce`* |
| **ia** | `zan` |
| **ie** | `zen` |
| **io** | `4` · `zon`? |
| **is** | `99` |
| **ol** | `fuz` |
| **os** | `ja` |
| **que** | `fre` · `fra` · `fri` |
| **ra** | `cal`* |
| **us** | `je` |
| **ña** | `ba` |

**4. Words with a sign of their own.** Each series is in alphabetical order: 135 *enemigo*, 204 *mente*, 209 *nuestro*, 223 *ocasión*, 253 *poder*, 274 *quando*, 288 *relación*.

*Attested in the Santa Cruz letters.* The support says in how many of the occurrences with a decipherment of the time K8 has that value; "V. G.", that it comes from Vander Galien's table.

| Sign | Read | Support |
|:---:|:---:|:---:|
| `xas` | aunque | 8/8 |
| `tar` | año | V. G. |
| `glu` | como | 36/39 |
| `par` | conuiene | 14/15 |
| `blo` | dios | 2/2 |
| `140` | ello | V. G. |
| `135` | enemigo | 13/14 |
| `139` | era | 15/21 |
| `40~` | fuerza | 5/6 |
| `65~` | gente | 18/23 |
| `71~` | guerra | 3/4 |
| `204` | mente | 7/7 |
| `223` | ocasion | 3/4 |
| `226` | paz | 2/2 |
| `228` | persona | 5/6 |
| `253` | poder | 4/4 |
| `274` | quando | 6/7 |
| `_66_` | seguridad | 4/4 |
| `_79_` | trato | 4/6 |

*Deduced here,* from the sense and from their place in the alphabetical order (test 4).

| Sign | Read | Why |
|:---:|:---:|:---|
| `hun` | consejo | "los consejos peligrosos"; hel compañía, hin confianza |
| `hol` | consideracion* | "cosa de consideracion"; hel compañía, hin confianza |
| `145` | escudo* | "dos millones i medio de escudos"; between 140 ello and 148 estado |
| `_xo_` | flaqueza? | fits its three places; it cannot be "libertad", which is flu in K8 |
| `yul` | hijo* | "de su hijo i priuado"; yel galera, yil ombre |
| `fle` | liga* | "fiados en las ligas"; flu libertad |
| `211` | nacion* | "inclinacion"; between 210 negocio and 212 nueua |
| `209` | nuestro | "a nuestros mayores enemigos", "a nuestros enemigos"; section N (207 Nápoles, 210 negocio) |
| `220` | otro | "nosotros", twice |
| `275` | rei | "al mayor rei", "este rei"; between 274 quando and 283 república |
| `288` | relacion* | same phrase as 84; between 283 república and 295 reino |
| `_60_` | sospecha? | "puede sospecharse"; section S (59 suceso, 62 socorro) |
| `84` | V.E.* | "como lo podra V.E. uer en esa relacion"; the same phrase stands in clear on f. 236r |

**5. Marks that change the sign.** The oval and the stroke of "era" and "ere" are in the Santa Cruz letters; so is "otra", with the two dots. The others were seen here.

| Mark | What it does | Examples |
|:---:|:---:|:---|
| a looped stroke above, `^` | doubles the sign | `f^` nn · `37^` ss · `95^` coco |
| two dots after, `:` | changes the final vowel | `220:` otra · `139:` ero · `140:` ella · `205:` misma · `hun:` conseja · `yil:` ombro · `da:` castiga* · `gos:` buena? · `60~:` forzosa? |
| a stroke after, `I` | the final vowel becomes "e" | `glu I` come («acomete», «acometellos») |
| a cross after, `t+` | the final vowel becomes "i"* | `fra t+ 139` qui-era («quiera») |
| two circles above, `oo` | doubles the sign* | `6oo` aa («conviniencia ay») |
| a crossed oval above, `ø` | cancels the sign | `78ø` · `9ø` |

The signs are written here as follows: `_xo_`, underlined; `~`, a tilde above; `4+`, with a bar; `q-`, a bar across the stem.

**6. Unread.** 5 signs, once each: `108:`, `25`, `_74_`, `ax`, `h`. The `25` lacks a figure hidden by the margin.

**How secure it is.** Of 863 signs, 746 have a value attested in the Santa Cruz letters, and 89 one deduced here and seen in several places or through a rule. That leaves 15 seen in one place only, 8 conjectures and 5 unread.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

---

### The letter reads almost continuously · 30 December 2026

![Two lines of the letter with the value of each sign below: "fuerzas no quiera Dios que yo lleve sobre hombros el peso de aconsejar una guerra que"](docs/img/clave_no_quiera_dios.jpg)

*Folio 235v, lines 16 and 17: "…fuerzas. No quiera Dios que yo lleve sobre hombros el peso de aconsejar una guerra, que…" (…strength. God forbid that I should bear on my shoulders the weight of advising a war, for…). In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*

**In one sentence:** with the table of the time and another look at the photograph, almost everything can be understood: it is advice on war.

- **The key has an owner.** It is Philip IV's royal cipher of 1624-1625. Its table had been published on Cyphersolver, by Brice Dudout, since 9 December; we did not know when we reconstructed ours. Andrew Sabo saw it on 27 December.
- **Fifteen signs corrected or completed with the photograph,** each with its reason ([details, in Spanish](analisis/repaso_v3.md)). One notation covered two different signs: one is *c*, and the other, *j* ("ventaja", "juzgar").
- **The marks follow a rule.** They explain at once "Francisco Cotin…", "fin no", "otras materias", "pero si" and "aconsejar".
- **Some of our own readings are corrected.** *Libertad* (liberty) was not that: in the table of the time that word has another sign. "Engañarles por la mano" (deceive them) is "ganarles por la mano" (forestall them). And the "atrevimien[t]o" further down was correctly written: the last sign is *to*; we had copied it wrongly.
- **The proposed words pass test 4** as a set. That does not make each one certain.

**The count.** 317 of 371 words sure (85.4%). On 27 December, by Cyphersolver's rule, it was 287 of 363 (79.1%). The division into words is not the same.

**What cannot be claimed.** That the reading is exact: it is by a single reader, and nobody has seen a decipherment of the time for this letter.

---

### Correction of the passages · 25 December 2026

![Line of the letter with the value of each sign below: "ingratitud ya treuimienlo"](docs/img/clave_atrevimiento.jpg)

*Folio 236r, line 5. It can be understood as "ingratitud y atrevimiento" (ingratitude and insolence), but the last sign stands for "lo", not "to": that is why we now write "atrevimien[t]o". Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*

- **Letters we had supplied without saying so are now marked,** as in "v[en]tura", "mi[ll]ones" or "atrevimien[t]o". Some are missing in the cipher and others look like slips by whoever enciphered it.
- **Three passages now stay closer to the cipher:** where we wrote "[y] medio" (and a half) it says "no medio" (not a half); the "sus" (their) before "subsidios" was one word too many; and we had skipped a "no" before "privado" (favourite).
- **The key, the transcription and the tests do not change.**

---

### Tests 1 to 3 and first reading · 25 December 2026

![Line of the letter with the value of its first signs below: "silanimidad ofensiva"](docs/img/clave_pusilanimidad.jpg)

*Folio 236r, line 4: "[la pu]silanimidad ofensiva…" (offensive pusillanimity). In red, what the first signs stand for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*

**In one sentence:** the key of 1622 does not work, but the letter has one of the same kind, and it has been possible to reconstruct it.

- **Coloma's known key is not this one:** what it gives looks no more like Spanish than a shuffled key does (test 1).
- **The table goes in rows,** like Ronquillo's of 1687. The signal is twice what was required (test 2).
- **The key works where nobody had looked:** phrases such as "sin medios para defenderse" (without means to defend themselves) can be read (test 3).
- **Recheck against the photographs.** Four signs were corrected and fourteen doubts removed ([details, in Spanish](analisis/repaso_v2.md)).

**Predictions that failed.** None of those of tests 2 and 3. The key of 1622 was the starting hypothesis, and it was discarded.

**What cannot be claimed.** That the reading is exact, or that we are the first to read it.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does Coloma's key of 1622 work as it stands? | **No** (p = 0.30 and 0.28, depending on how one doubtful sign is read) |
| 2 | Do the written syllables go in rows? | **Yes**, and they keep the vowel: advantage of 0.39 and 0.42; 0.20 was required |
| 3 | Does the closed key work on the ten lines set aside? | **Yes**: it keeps 89% of its advantage and gives a value to 84% of the signs |
| 4 | Do the words that the sense asks for fall under their letter in the alphabetical order? | **Yes** as a set: 17 of 39, against 5 by chance (p = 0.00025) |

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A second, independent transcription, preferably by a person.
3. Looking for the doubtful signs in other letters of 1624 in the same key, preferably with their decipherment: *flaqueza*, *liga*, *hijo*, *sospecha*.
4. Photographs with the volume opened wider, to see the line ends of f. 235v.

## Limits

- A single transcription, rechecked by someone who already knew the key. It is not an independent reading.
- On f. 235v the inner margin hides part of the last sign in some ten lines.
- The ten lines set aside have now been used and cannot serve as a test again. The same reader transcribed them, before having any key.
- The predictions were saved in files with their hash before checking them, but on the author's computer: the public history starts later and does not allow that order to be verified.
- Our own key was completed by hand from what the search program gave; that step cannot be repeated with a script. Test 3 was made with it; the present reading uses table v3.
- The controls are passages from *Don Quixote*; the diplomatic correspondence of 1624 may behave differently.
- In test 4 the gaps were marked out by someone who already had values in mind, and the three readers are models of the same family. It supports the set, not each word.
- That "this king", "his son" and the "favourite" are James I, Prince Charles and Buckingham is inferred.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_1624.en.md`](lectura_carta_1624.en.md) | **Reading** line by line, with the key |
| [`lectura_carta_1624.md`](lectura_carta_1624.md) | The same reading, in Spanish |
| [`informe_carta_1624.md`](informe_carta_1624.md) | Working record: tests and decisions (in Spanish) |
| [`resultados/transcripcion_v3.txt`](resultados/transcripcion_v3.txt) | The 863 signs, line by line |
| [`analisis/repaso_v3.md`](analisis/repaso_v3.md) | What was corrected against the photograph, and why (in Spanish) |
| [`analisis/tabla_1624_v3.py`](analisis/tabla_1624_v3.py) | The key of the present reading, with the support for each value |
| [`analisis/palabras_v3.txt`](analisis/palabras_v3.txt) | The division into words |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Transcription rules (in Spanish) |
| [`analisis/tabla_1624.py`](analisis/tabla_1624.py) | The closed key used in test 3 |
| [`resultados/`](resultados/) | Results, with their hashes in `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photographs: URL, date, licence and SHA-256 |

## How to reproduce it

It needs Python 3.11 with numpy and numba; for the figures, also Pillow and PyMuPDF. The photographs are not included: they can be downloaded from the BNE viewer following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/repetir.py . 1 2 3 4
python3 -I analisis/contar_v3.py . ver
```

The last command checks that the reading comes from the table sign by sign, and counts the words. The first only compares hashes. The second repeats the tests in a temporary copy, without touching the results, and needs *Don Quixote* in `datos/referencia/`; test 1 also needs the key of 1622 in `datos/raw/`. The transcription was made by a model looking at the images, so it cannot be repeated with a script.

## Credits

- Photographs: Biblioteca Nacional de España, *Papeles varios*, Mss/9373, images 238 to 240 ([record](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh)), CC BY 4.0.
- **Table of the time (K8):** Brice Dudout, in [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/dudout). Table from two other letters in the same key: [Craig Vander Galien](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/vandergalien). Both CC BY 4.0.
- **Identification of the key and first reading with it:** [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449), CC BY 4.0. The values of `275` (rey), `t+` (i), `I` (e) and `228` (persona) had been suggested earlier by Dan Bourdeau's review in the same issue.
- Coloma's key of 1622, used as a hypothesis: Brice Dudout, in [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), CC BY 4.0.
- The hint that the letter was undeciphered comes from the same catalogue ([entry 11987](https://cyphersolver.com/solve/11987.html)).
- Control text: *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
