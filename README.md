# The London letter of 1624: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1530-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1624).

> **Status: the key has been found and the enciphered part can be understood in places.** The table of signs was closed on some lines and worked on ten others that had been set aside. 49 signs remain unread, and it still needs to be reviewed by a human expert. [The line-by-line reading is here](lectura_carta_1624.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What can be understood](#what-can-be-understood-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 25 December 2026, after test 3, the recheck of the transcription and a correction of the passages.*

On 2 July 1624 the Spanish ambassador in London, Carlos Coloma according to the library's record, wrote to the Count-Duke of Olivares. Much of the letter is in the cipher writing that embassies used. It is kept at the Biblioteca Nacional de España (Mss/9373, ff. 235-236v). We looked online for earlier readings, not exhaustively, and found none; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to that seventeenth-century text.

![A page of the letter: three lines in Spanish and, below them, inside a red box, the first lines of syllables and numbers](docs/img/de_claro_a_cifra.jpg)

*Folio 235r. The box marks the first three lines in cipher, just after "…for Sanlúcar, in which he is to cross to Cales". Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the mark added.*

### What we know

- **There are 863 cipher signs in 57 lines**, of 175 different kinds: syllables, numbers and single letters.
- **It is not the key Coloma used in 1622** (test 1).
- **The written syllables go in rows:** the consonants change and the vowel is kept. *San, sen, sin, son, sun* are *la, le, li, lo, lu* (test 2).
- **The key works on text that was not used to make it.** On the ten lines set aside it keeps 89% of its advantage; 60% was required, and the wrong tables of the calibration reached 26% at most (test 3).
- **The end joins the text in clear.** The cipher ends with "…que lo [h]an publicado y lo publican" (for they have published it and publish it) and the letter goes on, without cipher: "in truth they have never heard flattery from me, but plain truths".

### What we do not know

- **What the whole letter says.** We can follow phrases, not a complete argument. Of the whole we can only say, as an **inference**, that it deals with the subsidies and the clergy, with the freedom with which people write, and with what it is best to do.
- **What 49 signs stand for**, nearly all of which occur once. Many are probably whole words.
- **Whether the values marked "?" are right**, among them *libertad* (liberty) and the name of Francis Cottington.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of [the London letter of 1687](https://github.com/coforfe/carta-londres-1687), the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the [Libro Mudo of the Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), with the same method: controls, predictions written before looking, and the provenance of every external file.

<!-- contexto -->
## Historical context and people

**Why it was written.** The plan to marry the Prince of Wales to the Infanta María had failed in 1623. In the spring of 1624 Parliament voted money for a war, and King James I declared the treaties with Spain broken.

**What was worrying them.** War seemed near, and the Spanish ambassadors lived amid hostility, at odds with the favourite, the Duke of Buckingham. The cipher speaks of subsidies, of the clergy, of “ingratitude and insolence” and of people “without means to defend themselves”. That all of it refers to that break is inferred.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg"><img src="docs/img/retratos/1624_carlos_coloma.jpg" width="110" alt="Portrait of Carlos Coloma"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Carlos_Coloma">Carlos Coloma</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg"><img src="docs/img/retratos/1624_olivares.jpg" width="110" alt="Portrait of The Count-Duke of Olivares"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Gaspar_de_Guzm%C3%A1n,_Count-Duke_of_Olivares">The Count-Duke of Olivares</a></b><br>recipient</sub></td>
</tr>
</table>

- *Writer:* **[Carlos Coloma](https://en.wikipedia.org/wiki/Carlos_Coloma)**, soldier and ambassador, according to the library's record.
- *Recipient:* the **[Count-Duke of Olivares](https://en.wikipedia.org/wiki/Gaspar_de_Guzm%C3%A1n,_Count-Duke_of_Olivares)**, Philip IV's chief minister.
- *Mentioned:* **[Francis Cottington](https://en.wikipedia.org/wiki/Francis_Cottington,_1st_Baron_Cottington)**, an English diplomat who knew Spain well (doubtful reading).

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Carlos Coloma:** engraving by Paulus Pontius after Van Dyck, before 1658. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg)
- **The Count-Duke of Olivares:** Diego Velázquez, 1638. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg)

</details>

<!-- /contexto -->

## What can be understood, in Spanish and English

Modern spelling, with punctuation added. "[…]" is what is not read; letters in [ ] are completed or amended; "(?)", what is doubtful. The asterisk marks the ten lines set aside. The translation is literal, as broken as the original. Reading by a Claude model, without expert review.

<!-- fragmentos -->
| Lines | Spanish | English |
|:---:|:---|:---|
| 235r.6-8 | «…si descargara su conciencia en pintar estas cosas, que (?) son, y en pedir venganza…» | …if he were to unburden his conscience in painting these things, that (?) are, and in asking for vengeance… |
| 235r.12 – 235v.1 | «…y es cosa [que] se admira ver la libertad (?) de las plumas con [que] se atreven a usar tan alto…» | …and it is a thing [that] one marvels at, to see the liberty (?) of the pens with [which] they dare to use so high… |
| 235v.2-5 | «…fiados en las […] ni [h]asta ahora han concluido, ni por v[en]tura conclui[rán] […] su[b]sidios…» | …trusting in the […] nor until now have they concluded, nor perchance will they conclu[de] […] subsidies… |
| 235v.6-8 | «…se ha dado; este (?) si llaman clero, no llega a dos mi[ll]ones, no medio…» | …has been given; this (?), if they call clergy, does not reach two mi[ll]ions, not a half… |
| 235v.9-11 | «…que a nosotros […] estuviésemos con la libertad (?) que […]s…» | …that we […] should be with the liberty (?) that […]… |
| 235v.12-13 | «…pasar por alto la […] qu[e] nos ha dado su temeridad…» | …to pass over the […] that their temerity has given us… |
| 235v.18-20 | «…me confieso por más apto para ser empleado en […] que (?) h[a] (?) menester…» | …I confess myself better suited to be employed in […] that (?) there is (?) need… |
| 235v.20-22* | «…[j]uzgar si […] o no […], si al fin se ha de […] escusar…» | …to [j]udge whether […] or not […], if in the end it is to be […] avoided… |
| 235v.23-26* | «…aguardar que (?) a los […]s les co[n]venga […] engañarles por la ma[no], ya que […] los vemos sin [e]llos, sin medios para defenderse…» | …to wait for (?) it to suit the […] […] to deceive them beforeha[nd], since […] we see them without them, without means to defend themselves… |
| 235v.27-30* | «…la […] intención se ha mostra[d]o […], antes que (?) a […] libertad (?) se le h[a]ce contra su natural incli[nación]…» | …the […] intention has been shown […], before (?) […] liberty (?) is done to him/them against their natural incli[nation]… |
| 236r.1-5 | «…los más peligrosos, y su […] no (?) privado nos [h]a[b]ría (?) de animar a nosotros para […] que (?) la pusilanimidad […], y en […]s la ingratitud y atrevimien[t]o…» | …the most dangerous, and his […] not (?) favourite ought (?) to encourage us to […] that (?) pusillanimity […], and in […] ingratitude and insolence… |
| 236r.6-8 | «…sobre esta, no (?) otr[a]s materias, nos dijo pocos días ha […] don [F]rancis Cottin[g]ton (?)» | …on this, not (?) other matters, don [F]rancis Cottin[g]ton (?) told us a few days ago […] |
| 236v.1-5 | (en claro: «tan ruin compañía como la mía,») «que […]ría y hablarles en tan diferente lenguaje, no serles [mol]esto mi conversación, que lo [h]an publicado y lo publican;» (sigue en claro: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas…») | (in clear: "such poor company as mine,") "that […] and to speak to them in so different a language, my conversation not being irksome (?) to them, for they have published it and publish it;" (then in clear: "in truth they have never heard flattery from me, but plain truths…") |

<!-- /fragmentos -->

Every line, sign by sign: [in English](lectura_carta_1624.en.md) · [in Spanish](lectura_carta_1624.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A manual **syllabic cipher with homophones and a nomenclator**, of the kind Spanish embassies used. Each sign stands for a letter, a syllable or a word. *Homophones* means that the commonest letters have several signs, to hide their frequency. The *nomenclator* is the list of words with a sign of their own.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down anywhere: it is **reconstructed** from the letter itself.

![Line of the letter with the value of each sign below: "sin medios para defenderse y no"](docs/img/clave_sin_medios.jpg)

*Folio 235v, line 26: "sin medios para defenderse, y no…" (without means to defend themselves, and not…). It is one of the ten lines set aside to check the key. In red, what each sign stands for. Photo: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; cropped, with the values added.*

**1. Syllables: other consonants, same vowel.** One syllable is written and another with the same vowel is read: `san, sen, sin, son, sun` are *la, le, li, lo, lu*. We have seen no alphabetical order in the consonants. Only those that occur in the letter are listed.

| Written | Read | Times |
|:---:|:---:|:---:|
| `an` · `en` · `in` · `on` | da · de · di · do | 31 |
| `cer` · `cir` · `çur` | fe · fi · fu | 8 |
| `za` · `ze` · `zo` · `zu` | ga · ge · go · gu | 12 |
| `san` · `sen` · `sin` · `son` · `sun` | la · le · li · lo · lu | 41 |
| `ta` · `te` · `ti` · `to` | ma · me · mi · mo | 20 |
| `ad` · `ed` · `id` · `od` | na · ne · ni · no | 22 |
| `xar` · `xer` · `xir` · `xor` · `xur` | pa · pe · pi · po · pu | 22 |
| `al` · `el` · `il` · `ol` | ra · re · ri · ro | 36 |
| `fra` · `fre` · `fri` | sa · se · si | 23 |
| `ha` · `he` · `hi` · `ho` · `hu` | sa · se · si · so · su | 33 |
| `lan` · `len` · `lin` · `lon` · `lun` | ta · te · ti · to · tu | 36 |
| `zan` · `zen` · `zon` | ya · ye · yo | 10 |

**2. Single letters.** The low numbers run partly in order: 6 to 8 are *a*; 9 to 11, *e*; 12 and 13, *d*; 16 to 19, *i*; 30 and 31, *u*.

| Letter | Signs |
|:---:|:---:|
| **a** | `6` · `7`? · `8` · `D` |
| **b** | `C`? · `p-` |
| **c** | `G`? · `q-` |
| **d** | `12` · `13` |
| **e** | `9` · `10` · `11` · `14`? |
| **g** | `ę` |
| **h** | `15`? · `7+` |
| **i** | `16` · `17`? · `18`? · `19` |
| **j** | `fa`? |
| **l** | `v` |
| **m** | `70` |
| **n** | `f` · `z` · `f^`? |
| **o** | `24` · `50` |
| **p** | `XX` |
| **q** | `32`? · `84`? · `37^`? · `xa`? |
| **r** | `36` · `xo` |
| **s** | `37` · `A` · `xu` · `fuz` |
| **t** | `75` |
| **u / v** | `20` · `30` · `31`? · `62` |
| **y** | `27` · `4+` |
| **z** | `52` |

**3. Syllables and words with a sign of their own.** Here too there is some order: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*.

| Read | Signs |
|:---:|:---:|
| **al** | `xe`? |
| **ar** | `tur`? |
| **as** | `97` |
| **ber** | `288`? |
| **ca** | `92` |
| **ci** | `94` |
| **co** | `95` |
| **cot** | `95^`? |
| **cu** | `96`? |
| **es** | `98` · `je` |
| **fe** | `ce` |
| **is** | `99`? |
| **libertad** | `_xo_`? |
| **llo** | `40~`? |
| **lo** | `209`? |
| **ma** | `hun` |
| **mo** | `228`? |
| **no** | `29` |
| **os** | `ja` |
| **otro** | `220` · `220:` |
| **qu** | `73`? |
| **que** | `274`? · `y`? · `glu` |
| **re** | `e`? |
| **to** | `61`? |
| **yo** | `4` |

How the signs are written here: `_xo_`, underlined; `^`, a t-shaped stroke above; `~`, a tilde above; `:`, two dots after; `+`, with a bar; `-`, a bar across the stem. "?" marks probable values and conjectures.

**4. Unread.** 49 different signs, nearly all of which occur once; many are probably whole words: `_xi_`, `139`, `140`, `135`, `275`, `I`, `ba`, `xas`, `108:`, `139:`, `140:`, `145`, `2`, `204`, `205:`, `21`, `223`, `226`, `253`, `38`, `6"`, `60`, `60~:`, `65~`, `71~`, `78^`, `9^`, `X+o`, `_60_`, `_66_`, `_74_`, `_79_`, `a`, `ax`, `blo`, `cal`, `da:`, `fle`, `gos:`, `h`, `hol`, `hun:`, `pa`, `par`, `t+`, `tar`, `xi`, `yil:`, `yul`.

**How secure it is.** Of 863 signs, 87% have a firm value and another 6% a probable one or a conjecture. 7% remain unread. The key was closed without looking at ten lines, and it worked on them (test 3). The twelve values added later, among them *libertad* and two of the signs for *que*, are not covered by that test.

**How it was found.** [Coloma's key of 1622](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), partly reconstructed by Brice Dudout, does not work for this letter (test 1). The idea of rows of syllables came from [Ronquillo's letter of 1687](https://github.com/coforfe/carta-londres-1687). It was tried here and worked (test 2).

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as they were written.*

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

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A second, independent transcription, preferably by a person.
3. Looking for other letters by Coloma from 1623 and 1624 in the same key: they would help with the signs that occur only once.
4. Photographs with the volume opened wider, to see the line ends of f. 235v.

## Limits

- A single transcription, rechecked by someone who already knew the key. It is not an independent reading.
- On f. 235v the inner margin hides part of the last sign in some ten lines.
- The ten lines set aside have now been used and cannot serve as a test again. The same reader transcribed them, before having any key.
- The predictions were saved in files with their hash before checking them, but on the author's computer: the public history starts later and does not allow that order to be verified.
- The key was completed by hand from what the search program gave; that step cannot be repeated with a script.
- The controls are passages from *Don Quixote*; the diplomatic correspondence of 1624 may behave differently.
- We take the writer's name from the library's record (NOT VERIFIED).

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_1624.en.md`](lectura_carta_1624.en.md) | **Reading** line by line, with the key |
| [`lectura_carta_1624.md`](lectura_carta_1624.md) | The same reading, in Spanish |
| [`informe_carta_1624.md`](informe_carta_1624.md) | Working record: tests and decisions (in Spanish) |
| [`resultados/transcripcion_v2.txt`](resultados/transcripcion_v2.txt) | The 863 signs, line by line |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Transcription rules (in Spanish) |
| [`analisis/tabla_1624.py`](analisis/tabla_1624.py) | The closed key used in test 3 |
| [`resultados/`](resultados/) | Results, with their hashes in `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photographs: URL, date, licence and SHA-256 |

## How to reproduce it

It needs Python 3.11 with numpy and numba; for the figures, also Pillow and PyMuPDF. The photographs are not included: they can be downloaded from the BNE viewer following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/repetir.py . 1 2 3
```

The first command only compares hashes. The second repeats the tests in a temporary copy, without touching the results, and needs *Don Quixote* in `datos/referencia/`; test 1 also needs the key of 1622 in `datos/raw/`. The transcription was made by a model looking at the images, so it cannot be repeated with a script.

## Credits

- Photographs: Biblioteca Nacional de España, *Papeles varios*, Mss/9373, images 238 to 240 ([record](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh)), CC BY 4.0.
- Coloma's key of 1622, used as a hypothesis: Brice Dudout, in [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), CC BY 4.0.
- The hint that the letter was undeciphered comes from the same catalogue ([entry 11987](https://cyphersolver.com/solve/11987.html)).
- Control text: *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
