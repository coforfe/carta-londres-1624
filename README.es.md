# La carta de Londres de 1624: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1530-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1624).

> **Estado: la clave está encontrada y la parte cifrada se entiende a trozos.** La tabla de signos se cerró con unas líneas y funcionó en otras diez que se habían guardado aparte. Quedan 49 signos sin leer, y falta que la revise una persona experta. [Aquí está la lectura, línea a línea](lectura_carta_1624.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Lo que se entiende](#lo-que-se-entiende-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 25 de diciembre de 2026, tras la prueba 3, el repaso de la transcripción y una corrección de los pasajes.*

El 2 de julio de 1624 el embajador español en Londres, Carlos Coloma según la ficha de la biblioteca, escribió al conde-duque de Olivares. Buena parte de la carta va en la escritura cifrada que usaban las embajadas. Se conserva en la Biblioteca Nacional de España (Mss/9373, ff. 235-236v). Hemos buscado lecturas anteriores en internet, sin agotarlo, y no hemos encontrado ninguna; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a ese texto del siglo XVII.

![Página de la carta: tres líneas en castellano y, debajo, dentro de un recuadro rojo, las primeras líneas de sílabas y números](docs/img/de_claro_a_cifra.jpg)

*Folio 235r. El recuadro marca las tres primeras líneas en cifra, justo después de «…para Sanlúcar, en que ha de pasar a Cales». Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **Hay 863 signos cifrados en 57 líneas**, de 175 clases distintas: sílabas, números y letras sueltas.
- **No es la clave que Coloma usaba en 1622** (prueba 1).
- **Las sílabas escritas van por filas:** cambian las consonantes y se conserva la vocal. *San, sen, sin, son, sun* son *la, le, li, lo, lu* (prueba 2).
- **La clave funciona en texto que no se usó para hacerla.** En las diez líneas reservadas conserva el 89 % de su ventaja; se pedía el 60 %, y las tablas equivocadas de la calibración llegaron como mucho al 26 % (prueba 3).
- **El final enlaza con el texto en claro.** La cifra acaba en «…que lo [h]an publicado y lo publican» y la carta sigue, sin cifra: «a la verdad nunca han oído de mí lisonjas, sino verdades llanas».

### Lo que no sabemos

- **Qué dice la carta entera.** Se siguen frases, no un discurso completo. Del conjunto solo podemos decir, como **inferencia**, que habla de los subsidios y el clero, de la libertad con que se escribe y de lo que conviene hacer.
- **Qué valen 49 signos**, casi todos con una sola aparición. Muchos serán palabras enteras.
- **Si aciertan los valores marcados con «?»**, entre ellos *libertad* y el nombre de Francis Cottington.
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de [la carta de Londres de 1687](https://github.com/coforfe/carta-londres-1687), las [pruebas del manuscrito Voynich](https://github.com/coforfe/voynich-decipherment-tests) y el [Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte), con el mismo método: controles, predicciones escritas antes de mirar y procedencia de cada archivo externo.

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** El plan de casar al príncipe de Gales con la infanta María había fracasado en 1623. En la primavera de 1624 el Parlamento aprobó dinero para una guerra y el rey Jacobo I dio por rotos los tratados con España.

**Qué preocupaba.** La guerra parecía cercana y los embajadores españoles vivían rodeados de hostilidad, enfrentados al favorito, el duque de Buckingham. La cifra habla de subsidios, del clero, de «la ingratitud y atrevimiento» y de gente «sin medios para defenderse». Que todo se refiera a esa ruptura es inferido.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg"><img src="docs/img/retratos/1624_carlos_coloma.jpg" width="110" alt="Retrato de Carlos Coloma"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_Coloma">Carlos Coloma</a></b><br>escribe</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg"><img src="docs/img/retratos/1624_olivares.jpg" width="110" alt="Retrato de El conde-duque de Olivares"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Conde-duque_de_Olivares">El conde-duque de Olivares</a></b><br>recibe</sub></td>
</tr>
</table>

- *Escribe:* **[Carlos Coloma](https://es.wikipedia.org/wiki/Carlos_Coloma)**, militar y embajador, según la ficha de la Biblioteca.
- *Recibe:* el **[conde-duque de Olivares](https://es.wikipedia.org/wiki/Conde-duque_de_Olivares)**, ministro principal de Felipe IV.
- *Se menciona a:* **[Francis Cottington](https://es.wikipedia.org/wiki/Francis_Cottington)**, diplomático inglés que conocía bien España (lectura dudosa).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Carlos Coloma:** grabado de Paulus Pontius según Van Dyck, antes de 1658. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Carlos_Coloma,_engraved_by_Paulus_Pontius_after_Anthony_van_Dyck.jpg)
- **El conde-duque de Olivares:** Diego Velázquez, 1638. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Conde-Duque_de_Olivares.jpg)

</details>

<!-- /contexto -->

## Lo que se entiende, en español y en inglés

En ortografía actual y con puntuación añadida. «[…]» es lo que no se lee; las letras entre [ ] están completadas o enmendadas; «(?)», lo dudoso. El asterisco marca las diez líneas reservadas. La traducción es literal, tan entrecortada como el original. Lectura de un modelo de Claude, sin revisión experta.

<!-- fragmentos -->
| Líneas | Español | Inglés |
|:---:|:---|:---|
| 235r.6-8 | «…si descargara su conciencia en pintar estas cosas, que (?) son, y en pedir venganza…» | …if he were to unburden his conscience in painting these things, that (?) are, and in asking for vengeance… |
| 235r.12 a 235v.1 | «…y es cosa [que] se admira ver la libertad (?) de las plumas con [que] se atreven a usar tan alto…» | …and it is a thing [that] one marvels at, to see the liberty (?) of the pens with [which] they dare to use so high… |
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

Todas las líneas, signo a signo: [lectura en español](lectura_carta_1624.md) · [en inglés](lectura_carta_1624.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica con homófonos y nomenclátor**, manual, de las que usaban las embajadas españolas. Cada signo representa una letra, una sílaba o una palabra. *Homófonos* quiere decir que las letras más usadas tienen varios signos, para esconder su frecuencia. El *nomenclátor* es la lista de palabras con signo propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita en ninguna parte: está **reconstruida** a partir de la propia carta.

![Línea de la carta con el valor de cada signo debajo: «sin medios para defenderse y no»](docs/img/clave_sin_medios.jpg)

*Folio 235v, línea 26: «sin medios para defenderse, y no…». Es una de las diez líneas reservadas para comprobar la clave. En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/9373, CC BY 4.0; recortada y con los valores añadidos.*

**1. Sílabas: otras consonantes, la misma vocal.** Se escribe una sílaba y se lee otra con la misma vocal: `san, sen, sin, son, sun` son *la, le, li, lo, lu*. No hemos visto un orden alfabético en las consonantes. Solo se ponen las que salen en la carta.

| Se escribe | Se lee | Veces |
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

**2. Letras sueltas.** Los números bajos van en parte por orden: 6 a 8 son *a*; 9 a 11, *e*; 12 y 13, *d*; 16 a 19, *i*; 30 y 31, *u*.

| Letra | Signos |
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

**3. Sílabas y palabras con signo propio.** También aquí hay orden: 92 *ca*, 94 *ci*, 95 *co*, 96 *cu*; 97 *as*, 98 *es*, 99 *is*.

| Se lee | Signos |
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

Cómo se escriben aquí los signos: `_xo_`, subrayado; `^`, un rasgo en forma de t encima; `~`, tilde encima; `:`, dos puntos detrás; `+`, con raya; `-`, raya en el palo. «?» marca los valores probables o conjeturas.

**4. Sin leer.** 49 signos distintos, casi todos con una sola aparición; muchos serán palabras enteras: `_xi_`, `139`, `140`, `135`, `275`, `I`, `ba`, `xas`, `108:`, `139:`, `140:`, `145`, `2`, `204`, `205:`, `21`, `223`, `226`, `253`, `38`, `6"`, `60`, `60~:`, `65~`, `71~`, `78^`, `9^`, `X+o`, `_60_`, `_66_`, `_74_`, `_79_`, `a`, `ax`, `blo`, `cal`, `da:`, `fle`, `gos:`, `h`, `hol`, `hun:`, `pa`, `par`, `t+`, `tar`, `xi`, `yil:`, `yul`.

**Cuánta seguridad hay.** De 863 signos, el 87 % tiene un valor firme y otro 6 %, uno probable o una conjetura. Queda sin leer el 7 %. La clave se cerró sin mirar diez líneas y funcionó en ellas (prueba 3). Los doce valores añadidos después, entre ellos *libertad* y dos de los *que*, no están cubiertos por esa prueba.

**Cómo se encontró.** La [clave de Coloma de 1622](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), reconstruida en parte por Brice Dudout, no sirve para esta carta (prueba 1). La idea de las filas de sílabas venía de [la carta de Ronquillo de 1687](https://github.com/coforfe/carta-londres-1687). Se probó aquí y funcionó (prueba 2).

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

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

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Una segunda transcripción independiente, a ser posible humana.
3. Buscar otras cartas de Coloma de 1623 y 1624 con la misma clave: ayudarían con los signos que salen una sola vez.
4. Fotos con el cuaderno más abierto, para ver los finales de línea del f. 235v.

## Límites

- Una sola transcripción, repasada por quien ya conocía la clave. No es una lectura independiente.
- En el f. 235v el margen interior tapa parte del último signo en una decena de líneas.
- Las diez líneas reservadas ya se han usado y no pueden servir de prueba otra vez. Las transcribió el mismo lector, antes de tener ninguna clave.
- Las predicciones se guardaron en archivos con su huella antes de comprobarlas, pero en el ordenador del autor: el historial público empieza después y no permite comprobar ese orden.
- La clave se completó a mano a partir de lo que daba el buscador; ese paso no se repite con un script.
- Los controles son trozos del *Quijote*; la correspondencia diplomática de 1624 puede comportarse de otra forma.
- Quién firma la carta lo tomamos de la ficha de la biblioteca (NO VERIFICADO).

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_1624.md`](lectura_carta_1624.md) | **Lectura** línea a línea, con la clave |
| [`lectura_carta_1624.en.md`](lectura_carta_1624.en.md) | La misma lectura, en inglés |
| [`informe_carta_1624.md`](informe_carta_1624.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/transcripcion_v2.txt`](resultados/transcripcion_v2.txt) | Los 863 signos, línea a línea |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | Reglas de transcripción |
| [`analisis/tabla_1624.py`](analisis/tabla_1624.py) | La clave cerrada con que se hizo la prueba 3 |
| [`resultados/`](resultados/) | Resultados, con sus huellas en `SHA256SUMS` |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11 con numpy y numba; para las figuras, también Pillow y PyMuPDF. Las fotos no se incluyen: se descargan del visor de la BNE siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/repetir.py . 1 2 3
```

La primera orden solo compara huellas. La segunda repite las pruebas en una copia temporal, sin tocar los resultados, y necesita el *Quijote* en `datos/referencia/`; la 1 necesita además la clave de 1622 en `datos/raw/`. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Papeles varios*, Mss/9373, imágenes 238 a 240 ([ficha](https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh)), CC BY 4.0.
- Clave de Coloma de 1622, usada como hipótesis: Brice Dudout, en [cyphersolver](https://github.com/dbourdeau/cyphersolver/tree/main/targets/coloma1622), CC BY 4.0.
- La pista de que la carta estaba sin descifrar viene del mismo catálogo ([entrada 11987](https://cyphersolver.com/solve/11987.html)).
- Texto de control: *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
