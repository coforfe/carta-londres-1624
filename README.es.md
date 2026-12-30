# La carta de Londres de 1624: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1841](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1624).

> **Estado: la parte cifrada se lee casi seguida.** De 371 palabras, 317 son seguras (85,4 %). Las demás dependen de un signo raro o de letras que tapa el margen, y van marcadas. La clave es la cifra real de Felipe IV de 1624-1625. Falta que la revise una persona experta. [Aquí está la lectura, línea a línea](lectura_carta_1624.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Lo que se entiende](#lo-que-se-entiende-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026, con la tabla de la época, un repaso de la foto y la prueba 4.*

El 2 de julio de 1624 el embajador español en Londres, Carlos Coloma, escribió al conde-duque de Olivares. Buena parte de la carta va en la escritura cifrada que usaban las embajadas. Se conserva en la Biblioteca Nacional de España (Mss/9373, ff. 235-236v). En la parte cifrada le aconseja adelantarse a Inglaterra y atacarla mientras está sin fuerzas.

Antes de la nuestra del 25 de diciembre no hemos encontrado ninguna lectura; no se ha mirado en archivos. El 27, [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449) la mejoró mucho al reconocer la clave. Esta edición parte de la suya.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a ese texto del siglo XVII.

![Página de la carta: tres líneas en castellano y, debajo, dentro de un recuadro rojo, las primeras líneas de sílabas y números](docs/img/de_claro_a_cifra.jpg)

*Folio 235r. El recuadro marca las tres primeras líneas en cifra, justo después de «…para Sanlúcar, en que ha de pasar a Cales». Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **Hay 863 signos cifrados en 57 líneas**, de 173 clases distintas: sílabas, números y letras sueltas.
- **La clave es la cifra real de Felipe IV de 1624-1625.** Brice Dudout había reconstruido su tabla con veinte cartas de Santa Cruz que conservan el descifrado de la época. Andrew Sabo vio que esta carta usa la misma. De los 863 signos, 746 tienen su valor atestiguado en aquellas cartas.
- **La clave que habíamos sacado aquí solo con la carta iba bien encaminada.** Funcionó en las diez líneas reservadas (prueba 3), y 75 de los 88 valores comunes coinciden con la tabla de la época. Los otros 13 no, y ahí estaban los errores que más estorbaban: tres signos de *que*, que leíamos *se*, *si* y *sa*.
- **Las marcas cambian el signo.** En la foto se ve que un rasgo con lazo encima lo dobla, y que dos puntos detrás le cambian la vocal final: *consejo* pasa a *conseja*.
- **Las palabras que pide el sentido caen en su sitio del orden alfabético.** Tres lectores que no conocían la tabla propusieron palabras para trece signos; coinciden con la letra que toca 17 veces de 39, y al azar, unas 5 (prueba 4).
- **La firma es de Coloma.** «Don Carlos Colom…» se lee al final del f. 236v; el margen corta la última letra.

### Lo que dice (inferido)

- Se queja del trato que han recibido y de las «plumas» que ofenden «al mayor rey».
- Cree que Inglaterra no puede hacer gran cosa ese año: sus ligas no están cerradas, y los subsidios no llegan a dos millones y medio de escudos.
- Aconseja no dejar pasar la ocasión: el que ataca lleva ventaja, y conviene «ganarles por la mano» mientras están «sin fuerzas, sin medios para defenderse».
- Dice que «este rey» sigue, contra su inclinación, «los consejos peligrosos de su hijo y privado». Serían Jacobo I, el príncipe Carlos y el duque de Buckingham.

### Lo que no sabemos

- **Qué valen cinco signos**, que salen una vez cada uno.
- **Si aciertan los 21 valores marcados con `*` o `?`**, entre ellos *flaqueza*, que aparece tres veces, y *liga* o *hijo*.
- **Qué decían las letras que faltan,** casi todas tapadas por el margen del f. 235v. Las hemos completado por el sentido en 28 palabras, que no se cuentan como seguras.
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de [la carta de Londres de 1687](https://github.com/coforfe/carta-londres-1687), las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y el [Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), con el mismo método: controles, predicciones escritas antes de mirar y procedencia de cada archivo externo.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** El plan de casar al príncipe de Gales con la infanta María había fracasado en 1623. En la primavera de 1624 el Parlamento aprobó dinero para una guerra y el rey Jacobo I dio por rotos los tratados con España.

**Qué preocupaba.** La guerra parecía cercana y los embajadores españoles vivían rodeados de hostilidad, enfrentados al favorito, el duque de Buckingham. La cifra echa cuentas de los subsidios, critica al rey por seguir «los consejos peligrosos de su hijo y privado» y propone «ganarles por la mano». Que el hijo y el privado sean el príncipe Carlos y Buckingham es inferido.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg"><img src="docs/img/retratos/1624_carlos_coloma.jpg" width="110" alt="Retrato de Carlos Coloma"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_Coloma">Carlos Coloma</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg"><img src="docs/img/retratos/1624_olivares.jpg" width="110" alt="Retrato de El conde-duque de Olivares"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Conde-duque_de_Olivares">El conde-duque de Olivares</a></b><br>recibe</sub></td>
</tr>
</table>

- *Escribe:* **[Carlos Coloma](https://es.wikipedia.org/wiki/Carlos_Coloma)**, militar y embajador; su firma está al final.
- *Recibe:* el **[conde-duque de Olivares](https://es.wikipedia.org/wiki/Conde-duque_de_Olivares)**, ministro principal de Felipe IV.
- *Se menciona a:* el **[marqués de la Hinojosa](https://es.wikipedia.org/wiki/Juan_de_Mendoza_y_Velasco)**, que acababa de salir de Londres; **[Jacobo I](https://es.wikipedia.org/wiki/Jacobo_I_de_Inglaterra_y_VI_de_Escocia)** de Inglaterra, «este rey»; su hijo **[Carlos](https://es.wikipedia.org/wiki/Carlos_I_de_Inglaterra)**, príncipe de Gales, y el privado, el **[duque de Buckingham](https://es.wikipedia.org/wiki/George_Villiers,_I_duque_de_Buckingham)** (inferido); y **[Francis Cottington](https://es.wikipedia.org/wiki/Francis_Cottington)**, diplomático inglés que conocía bien España (en la cifra, «don Francisco Cotinton», con un signo dudoso).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Carlos Coloma:** grabado de Paulus Pontius según Van Dyck, antes de 1658. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg)
- **El conde-duque de Olivares:** Diego Velázquez, 1638. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg)

</details>

<!-- /contexto -->

## Lo que se entiende, en español y en inglés

<!-- fragmentos -->
Ortografía actual, con puntuación añadida. «[…]» es lo que no se lee; las letras entre [ ] las tapa el margen o faltan en la cifra; «(?)», conjetura; el asterisco, una palabra que depende de un signo visto en un solo sitio. Lectura de un modelo de Claude, sin revisión experta.

| Líneas | Español | Inglés |
|:---:|:---|:---|
| 235r.1-4 | (en claro: «…en que ha de pasar a Cales») «con la poca seguridad que puede sospecharse (?) de la malicia de esta gente y de la insolencia de los holandeses, de que no se han visto pequeñas señales» (en claro: «Dios le pase…») | (in clear: "…in which he is to cross to Cales") "with the scant safety that may be suspected (?) from the malice of these people and from the insolence of the Dutch, of which no small signs have been seen" (in clear: "May God see him across…") |
| 235r.5-11 | «que, aunque fuera menos irritado de lo que va, creo que descargara su conciencia en pintar estas cosas como son y en pedir venganza de un trato tan bárbaro y tan indigno, que tiene ofendidos hasta a nuestros mayores enemigos, | "who, even if he were leaving less angry than he is, would, I believe, unburden his conscience by painting these things as they are and by asking for vengeance for treatment so barbarous and so unworthy that it has offended even our greatest enemies, |
| 235r.11 a 235v.1 | como lo podrá Vuestra Excelencia* ver en esa relación* del incógnito. Y es cosa que admira ver la flaqueza (?) de las plumas con que se atreven a volar tan alto y a ofender al mayor rey del […] | as Your Excellency* will be able to see in that account* by the unknown man. And it is a wonder to see the weakness (?) of the feathers with which they dare to fly so high and to offend the greatest king of the […] |
| 235v.2-8 | […] fiados en las ligas*, que ni hasta ahora han concluido ni por v[en]tura concluirán*, y en […] t[re]s subsidios, que con todos sus a[dhe]rentes, y con lo que ha dado este que llaman clero, no llega a dos mi[ll]ones y medio de escudos*, […] ya […] | […] trusting in the leagues*, which they have not concluded until now nor perhaps ever will*, and in […] th[re]e subsidies, which with all that g[oe]s with them, and with what this so-called clergy has given, do not reach two and a half mi[ll]ion escudos*, […] now […] |
| 235v.9-15 | poder obrar* cosa de consideración* este año; como [si] a nosotros, aunque estuviésemos con la flaqueza (?) que ellos, se nos hubi[es]e de pasar por alto la ocasión qu[e] nos ha dado su temeridad, y la ve[nta]ja que lleva el que acomete, aun [en]tre personas iguales en ánimo y e[n] fuerzas. | to be able to do* anything of consequence* this year; as [if] we, even were we as weak (?) as they are, should let slip the opportunity tha[t] their rashness has given us, and the adv[anta]ge that he who attacks has, even [be]tween persons equal in spirit and i[n] strength. |
| 235v.16-21 | No quiera* Dios que yo lleve sobre [h]ombros el peso de aconsejar una guerra, que cierto me confieso por más apto para ser empleado en ella, cuando [sea] menester, que para juzgar si conviene o no conviene; | God forbid* that I should bear on my shoulders the weight of advising a war, for indeed I confess myself fitter to be employed in it, when need [be], than to judge whether it is advisable or not; |
| 235v.21-26 | pero, si al fin no se ha de [poder] excusar, ¿qué conveniencia* hay* más [en] aguardar* cuando a nuestros enemigos les co[n]venga, que en ganarles por la ma[no] y acometellos cuando los vemos sin fuerzas, sin medios para defenderse? | but, if in the end it [can]not be avoided, what more advantage* is there* [in] waiting* until it su[i]ts our enemies than in forest[all]ing them and attacking them while we see them without strength, without means to defend themselves? |
| 235v.26 a 236r.5 | Y no [es] ta[l] la buena (?) intención que ha mostrado este rey para dejarle e[n] paz; antes, la misma flaqueza (?) que le h[a]ce, contra su natural inclinación*, [se]guir los consejos peligrosos de su hijo* y privado nos habría de animar a nosotros para castigar* en él la pusilanimidad ofensiva y en ellos la ingratitud y atrevimiento.» | And the good (?) intention that this king has shown is not su[ch] that he should be left i[n] peace; rather, the very weakness (?) that m[a]kes him, against his natural inclination*, [fo]llow the dangerous counsels of his son* and of his favourite ought to encourage us to punish* in him the offensive faint-heartedness, and in them the ingratitude and insolence." |
| 236r.6-8 | «de lo que sobre esta y otras materias nos dijo* pocos días ha don Francisco Cotinton (?)» | "of what don Francis Cottington (?) told* us a few days ago on this and other matters" |
| 236v.1-5 | (en claro: «…que no tan ruin compañía como la mía,») «que forzosamente (?) [h]abría de hablarles en tan diferente* lenguaje, y serles de […] [g]usto mi conversación, como lo [h]an publicado y lo publican;» (en claro: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas y apuradas…») | (in clear: "…than such poor company as mine,") "who would necessarily (?) have to speak to them in so different* a language, and my conversation be to them of […] [p]leasure, as they have published and publish it;" (in clear: "in truth they have never heard flattery from me, but plain and proven truths…") |

| Palabras | Cuántas | Parte |
|:---:|:---:|:---:|
| Seguras: todos sus signos son firmes | 317 | 85,4 % |
| Con un signo visto en un solo sitio | 15 | 4,0 % |
| Con una conjetura | 8 | 2,2 % |
| Con letras tapadas por el margen o que faltan | 28 | 7,5 % |
| Con un signo sin leer o un descuido | 3 | 0,8 % |
| **Total** | 371 | 100,0 % |

<!-- /fragmentos -->

Todas las líneas, signo a signo: [lectura en español](lectura_carta_1624.md) · [en inglés](lectura_carta_1624.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual. Cada signo vale por una letra, una sílaba o una palabra. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras con signo propio.

**De quién es la clave.** Es la **cifra real de Felipe IV de 1624-1625**. Brice Dudout reconstruyó su tabla ([K8](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/dudout)) con veinte cartas de los papeles de Santa Cruz que conservan el descifrado de la época, y Craig Vander Galien sacó otra, aparte, de dos de esas cartas ([V. G.](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/vandergalien)). [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449) vio que esta carta usa la misma. Aquí la clave se había reconstruido antes solo con la carta, y más de ocho de cada diez valores comunes coinciden (75 de 88 según Sabo).

![Línea de la carta con el valor de cada signo debajo: «sin medios para defenderse y no»](docs/img/clave_sin_medios.jpg)

*Folio 235v, línea 26: «sin medios para defenderse y no…». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*

Solo se ponen los signos que salen en la carta. Sin marca, valor firme; `*`, visto en un solo sitio, pero con otro apoyo; `?`, conjetura.

**1. Sílabas por filas: otras consonantes, la misma vocal.** `san, sen, sin, son, sun` son *la, le, li, lo, lu*.

| Se escribe | Se lee | Veces |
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

**2. Letras sueltas.**

| Letra | Signos |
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

**3. Otras sílabas.** Los números van en parte por orden: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*. Hay tres signos para *que*.

| Se lee | Signos |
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

**4. Palabras con signo propio.** Van por orden alfabético en cada serie: 135 *enemigo*, 204 *mente*, 209 *nuestro*, 223 *ocasión*, 253 *poder*, 274 *cuando* (con q), 288 *relación*.

*Atestiguadas en las cartas de Santa Cruz.* El apoyo dice en cuántas de las apariciones con descifrado de la época tiene K8 ese valor; «V. G.», que viene de la tabla de Vander Galien.

| Signo | Se lee | Apoyo |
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

*Deducidas aquí,* por el sentido y por el sitio que ocupan en el orden alfabético (prueba 4).

| Signo | Se lee | Por qué |
|:---:|:---:|:---|
| `hun` | consejo | «los consejos peligrosos»; hel compañía, hin confianza |
| `hol` | consideracion* | «cosa de consideracion»; hel compañía, hin confianza |
| `145` | escudo* | «dos millones i medio de escudos»; entre 140 ello y 148 estado |
| `_xo_` | flaqueza? | encaja en sus tres sitios; no puede ser «libertad», que es flu en K8 |
| `yul` | hijo* | «de su hijo i priuado»; yel galera, yil ombre |
| `fle` | liga* | «fiados en las ligas»; flu libertad |
| `211` | nacion* | «inclinacion»; entre 210 negocio y 212 nueua |
| `209` | nuestro | «a nuestros mayores enemigos», «a nuestros enemigos»; sección N (207 Nápoles, 210 negocio) |
| `220` | otro | «nosotros», dos veces |
| `275` | rei | «al mayor rei», «este rei»; entre 274 quando y 283 república |
| `288` | relacion* | igual que 84; entre 283 república y 295 reino |
| `_60_` | sospecha? | «puede sospecharse»; sección S (59 suceso, 62 socorro) |
| `84` | V.E.* | «como lo podra V.E. uer en esa relacion»; la misma frase está en claro en el f. 236r |

**5. Marcas que cambian el signo.** La del óvalo y el trazo de «era» y «ere» están en las cartas de Santa Cruz; «otra», con los dos puntos, también. Las demás se han visto aquí.

| Marca | Qué hace | Ejemplos |
|:---:|:---:|:---|
| rasgo con lazo encima, `^` | dobla el signo | `f^` nn · `37^` ss · `95^` coco |
| dos puntos detrás, `:` | cambia la vocal final | `220:` otra · `139:` ero · `140:` ella · `205:` misma · `hun:` conseja · `yil:` ombro · `da:` castiga* · `gos:` buena? · `60~:` forzosa? |
| trazo detrás, `I` | la vocal final pasa a «e» | `glu I` come («acomete», «acometellos») |
| cruz detrás, `t+` | la vocal final pasa a «i»* | `fra t+ 139` qui-era («quiera») |
| dos círculos encima, `oo` | dobla el signo* | `6oo` aa («conviniencia ay») |
| óvalo cruzado encima, `ø` | anula el signo | `78ø` · `9ø` |

Los signos se escriben aquí así: `_xo_`, subrayado; `~`, tilde encima; `4+`, con raya; `q-`, raya en el palo.

**6. Sin leer.** 5 signos, una vez cada uno: `108:`, `25`, `_74_`, `ax`, `h`. Del `25` falta una cifra que tapa el margen.

**Cuánta seguridad hay.** De 863 signos, 746 tienen un valor atestiguado en las cartas de Santa Cruz, y 89, uno deducido aquí y visto en varios sitios o por una regla. Quedan 15 vistos en un solo sitio, 8 conjeturas y 5 sin leer.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### La carta se lee casi seguida · 30 de diciembre de 2026

![Dos líneas de la carta con el valor de cada signo debajo: «fuerzas no quiera Dios que yo lleve sobre hombros el peso de aconsejar una guerra que»](docs/img/clave_no_quiera_dios.jpg)

*Folio 235v, líneas 16 y 17: «…fuerzas. No quiera Dios que yo lleve sobre hombros el peso de aconsejar una guerra, que…». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** con la tabla de la época y mirando otra vez la foto, casi todo se entiende: es un consejo de guerra.

- **La clave tiene dueño.** Es la cifra real de Felipe IV de 1624-1625. Su tabla estaba publicada en Cyphersolver, por Brice Dudout, desde el 9 de diciembre; no lo sabíamos cuando reconstruimos la nuestra. Lo vio Andrew Sabo el 27 de diciembre.
- **Quince signos corregidos o completados con la foto,** cada uno con su motivo ([detalle](analisis/repaso_v3.md)). Bajo una misma anotación había dos signos distintos: uno es *c*, y el otro, *j* («ventaja», «juzgar»).
- **Las marcas tienen regla.** Explican de una vez «Francisco Cotin…», «fin no», «otras materias», «pero si» o «aconsejar».
- **Se corrigen lecturas nuestras.** *Libertad* no lo era: en la tabla de la época esa palabra tiene otro signo. «Engañarles por la mano» es «ganarles por la mano». Y el «atrevimien[t]o» de más abajo estaba bien escrito: el último signo es *to*; lo habíamos copiado mal.
- **Las palabras propuestas pasan la prueba 4** en conjunto. Eso no asegura cada una.

**La cuenta.** 317 de 371 palabras seguras (85,4 %). El 27 de diciembre, con la regla de Cyphersolver, eran 287 de 363 (79,1 %). La división en palabras no es la misma.

**Lo que no se puede afirmar.** Que la lectura sea exacta: es de un solo lector, y nadie ha visto un descifrado de la época de esta carta.

---

### Corrección de los pasajes · 25 de diciembre de 2026

![Línea de la carta con el valor de cada signo debajo: «ingratitud ya treuimienlo»](docs/img/clave_atrevimiento.jpg)

*Folio 236r, línea 5. Se entiende «ingratitud y atrevimiento», pero el último signo vale «lo», no «to»: por eso ahora ponemos «atrevimien[t]o». Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*

- **Se marcan letras que habíamos completado sin decirlo,** como en «v[en]tura», «mi[ll]ones» o «atrevimien[t]o». Algunas faltan en la cifra y otras parecen descuidos de quien cifró.
- **Tres pasajes quedan más pegados a la cifra:** donde pusimos «[y] medio» dice «no medio»; el «sus» de «sus subsidios» sobraba, y nos habíamos saltado un «no» antes de «privado».
- **La clave, la transcripción y las pruebas no cambian.**

---

### Pruebas 1 a 3 y primera lectura · 25 de diciembre de 2026

![Línea de la carta con el valor de sus primeros signos debajo: «silanimidad ofensiva»](docs/img/clave_pusilanimidad.jpg)

*Folio 236r, línea 4: «[la pu]silanimidad ofensiva…». En rojo, lo que valen los primeros signos. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** la clave de 1622 no sirve, pero la carta tiene una del mismo tipo, y se ha podido reconstruir.

- **La clave conocida de Coloma no es esta:** lo que da no se parece al castellano más que una clave barajada (prueba 1).
- **La tabla va por filas,** como la de Ronquillo de 1687. La señal es el doble de la que se pedía (prueba 2).
- **La clave funciona donde no se había mirado:** se leen frases como «sin medios para defenderse» (prueba 3).
- **Repaso en las fotos.** Se corrigieron cuatro signos y se quitaron catorce dudas ([detalle](analisis/repaso_v2.md)).

**Predicciones que fallaron.** Ninguna de las de las pruebas 2 y 3. La clave de 1622 era la hipótesis de partida, y se descartó.

**Lo que no se puede afirmar.** Que la lectura sea exacta, ni que seamos los primeros en leerla.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Sirve la clave de Coloma de 1622 tal como está? | **No** (p = 0,30 y 0,28, según cómo se lea un signo dudoso) |
| 2 | ¿Van por filas las sílabas escritas? | **Sí**, y conservan la vocal: ventaja de 0,39 y 0,42; hacía falta 0,20 |
| 3 | ¿Funciona la clave cerrada en las diez líneas reservadas? | **Sí**: conserva el 89 % de su ventaja y da valor al 84 % de los signos |
| 4 | ¿Caen las palabras que pide el sentido en su letra del orden alfabético? | **Sí** en conjunto: 17 de 39, frente a 5 al azar (p = 0,00025) |

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Una segunda transcripción independiente, a ser posible humana.
3. Buscar los signos dudosos en otras cartas de 1624 con la misma clave, a ser posible con su descifrado: *flaqueza*, *liga*, *hijo*, *sospecha*.
4. Fotos con el cuaderno más abierto, para ver los finales de línea del f. 235v.

## Límites

- Una sola transcripción, repasada por quien ya conocía la clave. No es una lectura independiente.
- En el f. 235v el margen interior tapa parte del último signo en una decena de líneas.
- Las diez líneas reservadas ya se han usado y no pueden servir de prueba otra vez. Las transcribió el mismo lector, antes de tener ninguna clave.
- Las predicciones se guardaron en archivos con su huella antes de comprobarlas, pero en el ordenador del autor: el historial público empieza después y no permite comprobar ese orden.
- La clave propia se completó a mano a partir de lo que daba el buscador; ese paso no se repite con un script. Con ella se hizo la prueba 3; la lectura actual usa la tabla v3.
- Los controles son trozos del *Quijote*; la correspondencia diplomática de 1624 puede comportarse de otra forma.
- En la prueba 4, los huecos los delimitó quien ya tenía valores en la cabeza, y los tres lectores son modelos de la misma familia. Avala el conjunto, no cada palabra.
- Que «este rey», «su hijo» y el «privado» sean Jacobo I, el príncipe Carlos y Buckingham es inferido.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_1624.md`](lectura_carta_1624.md) | **Lectura** línea a línea, con la clave |
| [`lectura_carta_1624.en.md`](lectura_carta_1624.en.md) | La misma lectura, en inglés |
| [`informe_carta_1624.md`](informe_carta_1624.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/transcripcion_v3.txt`](resultados/transcripcion_v3.txt) | Los 863 signos, línea a línea |
| [`analisis/repaso_v3.md`](analisis/repaso_v3.md) | Lo que se corrigió mirando la foto, y por qué |
| [`analisis/tabla_1624_v3.py`](analisis/tabla_1624_v3.py) | La clave de la lectura actual, con el apoyo de cada valor |
| [`analisis/palabras_v3.txt`](analisis/palabras_v3.txt) | La división en palabras |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Reglas de transcripción |
| [`analisis/tabla_1624.py`](analisis/tabla_1624.py) | La clave cerrada con que se hizo la prueba 3 |
| [`resultados/`](resultados/) | Resultados, con sus huellas en `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11 con numpy y numba; para las figuras, también Pillow y PyMuPDF. Las fotos no se incluyen: se descargan del visor de la BNE siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/repetir.py . 1 2 3 4
python3 -I analisis/contar_v3.py . ver
```

La última orden comprueba que la lectura sale de la tabla signo a signo y cuenta las palabras. La primera solo compara huellas. La segunda repite las pruebas en una copia temporal, sin tocar los resultados, y necesita el *Quijote* en `datos/referencia/`; la 1 necesita además la clave de 1622 en `datos/raw/`. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Papeles varios*, Mss/9373, imágenes 238 a 240 ([ficha](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh)), CC BY 4.0.
- **Tabla de la época (K8):** Brice Dudout, en [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/dudout). Tabla de otras dos cartas de la misma clave: [Craig Vander Galien](https://github.com/dbourdeau/cyphersolver/tree/main/targets/santacruz1624/vandergalien). Las dos, CC BY 4.0.
- **Identificación de la clave y primera lectura con ella:** [Andrew Sabo](https://github.com/dbourdeau/cyphersolver/issues/4449), CC BY 4.0. Los valores de `275` (rey), `t+` (i), `I` (e) y `228` (persona) los sugirió antes la revisión de Dan Bourdeau en ese mismo aviso.
- Clave de Coloma de 1622, usada como hipótesis: Brice Dudout, en [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), CC BY 4.0.
- La pista de que la carta estaba sin descifrar viene del mismo catálogo ([entrada 11987](https://cyphersolver.com/solve/11987.html)).
- Texto de control: *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
