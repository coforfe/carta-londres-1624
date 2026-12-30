# Carta de Londres de 1624 · estado y pruebas

Carlos Coloma (firma al final del f. 236v) al conde-duque de Olivares, Londres, 2 de julio de 1624. BNE, Mss/9373, ff. 235-236v.

- **Transcripción (v1, 2026-12-25):** 57 líneas, 863 signos, 178 distintos, unos 30 dudosos. Un solo lector (IA).
  `resultados/transcripcion_v1.txt`, reglas en `analisis/protocolo_transcripcion.md`.
- **Repaso en las fotos (v2, 2026-12-25):** cuatro signos corregidos y catorce dudas quitadas, con su motivo en `analisis/repaso_v2.md`. Lo hizo el mismo lector, que ya
  conocía la clave: no es una lectura independiente. La v1 no se toca; las pruebas 1 a 3 se hicieron con ella.
- **Reserva:** f. 235v, líneas 21 a 30. **Abierta y gastada en la prueba 3.**
- **Clave propia encontrada (2026-12-25):** se lee el 93 % de los signos; el 87 % con valores firmes y el resto con valores probables o conjeturas. Clave, sistema y lectura en `lectura_carta_1624.md`.
- **Tercera edición (2026-12-30):** la clave es la cifra real de Felipe IV de 1624-1625, la tabla K8 de Brice Dudout; lo vio Andrew Sabo (Cyphersolver, aviso 4449). Transcripción v3 con quince
  cambios vistos en la foto (`analisis/repaso_v3.md`), tabla v3 con el apoyo de cada valor (`analisis/tabla_1624_v3.py`) y división en palabras (`analisis/palabras_v3.txt`).
  **317 de 371 palabras seguras (85,4 %);** 15 dependen de un signo visto en un solo sitio, 8 de una conjetura, 28 tienen letras tapadas o que faltan y 3, un signo sin leer.
- **Falta:** cinco signos sin valor, una lectura independiente y la revisión por una persona experta. Publicado desde el 2026-12-25 en https://github.com/coforfe/carta-londres-1624.

### Prueba 1 · ¿Sirve la clave de Coloma de 1622 tal como está? (2026-12-25)

- **Scripts:** `analisis/prueba_clave1622.py` · **Semilla:** 20281001
- **Predicción sellada:** `resultados/prueba_clave1622_prediccion.json` (SHA-256 en el archivo `.sha256`), escrita antes de comprobar.
- **Antes de mirar:** el método reconoce la clave correcta 40 de 40 veces y acepta una falsa 1 de 40. Serviría con p ≤ 0,005 en una de las dos lecturas y z ≥ 3.
- **Resultado:** **no sirve.** Lectura literal: z = 0,59, p = 0,30. Leyendo «ja» como «sa»: z = 0,62, p = 0,28. Lo que da la clave no se parece al
  castellano más que una clave barajada.
- **Límite:** solo el 43-46 % de los signos de la carta existe en la clave de 1622, que además es parcial. Descarta que sea la misma tabla; no
  descarta que sea del mismo tipo (sílabas en filas).

- **Cambio posterior:** solo la ruta del texto de control en el script, para que funcione en otros ordenadores. El resultado se repite idéntico.

### Prueba 2 · ¿Van por filas las sílabas escritas? (2026-12-25)

- **Scripts:** `analisis/prueba_filas.py` (motor de la prueba 38 de 1687, sin cambios) · **Semilla:** 20281002
- **Orden:** `python3 -I analisis/prueba_filas.py . calibrar a|b`, `sellar.py`, `prueba_filas.py . comprobar`
- **Predicción sellada:** `resultados/prueba_filas_prediccion.json`.
- **Antes de mirar:** en cartas de control se ve 12 de 12 veces si la vocal se conserva y 5 de 6 si las vocales cambian de orden. Sería «sí» con una ventaja
  mayor de 0,20 sobre las filas barajadas. El umbral se subió de 0,10 a 0,20 tras calibrar, porque con 0,10 había una falsa alarma en 12.
- **Resultado:** **sí.** Ventaja 0,39 conservando la vocal y 0,42 buscando el orden de las vocales; en este segundo caso, el orden encontrado es también a, e, i, o, u.
- **Límite:** dice que hay filas, no que cada valor sea correcto. Eso lo mira la prueba 3.

### Edición: cómo se cerró la tabla

Con las filas fijas, `analisis/afinar.py` y `afinar2.py` buscaron los signos sueltos en las 47 líneas no reservadas. Los valores se eligieron a mano a partir de eso y de
las palabras completas que salían; lo que no estaba claro se dejó sin valor. Tabla cerrada: `analisis/tabla_1624.py`.

### Prueba 3 · ¿Funciona la tabla en el pasaje reservado? (2026-12-25)

- **Scripts:** `analisis/prueba_reserva.py`, `analisis/tabla_1624.py` · **Semilla:** 20281003
- **Predicción sellada:** `resultados/prueba_reserva_prediccion.json`.
- **Antes de mirar:** sería «sí» si conserva 0,60 o más de la ventaja que tiene en lo ya usado, con p < 0,001. En la calibración, 120 tablas equivocadas llegaron como mucho a 0,26.
- **Resultado:** **sí.** Conserva 0,89; ninguna de 2.000 tablas barajadas la iguala (p = 0,0005). Lee el 84 % de los 154 signos reservados. Se leen «sin medios para
  defenderse», «engañarles por la mano» y «contra su natural».
- **Límite:** la reserva la transcribió el mismo lector, aunque antes de tener ninguna clave. La prueba avala la tabla en conjunto, no cada signo raro.
- **Visto después:** la serie 92 ca, 94 ci, 95 co pide 96 = cu, y en la reserva «es·96·sa·r» da «escusar».

### Prueba 4 · ¿Caen las palabras que pide el sentido en su letra del orden alfabético? (2026-12-30)

- **Scripts:** `analisis/prueba_secciones.py` · **Semilla:** 20281004
- **Orden:** `python3 -I analisis/prueba_secciones.py . calibrar`, sellado, respuestas de los lectores en `resultados/prueba_secciones_lector{1,2,3}.json`, `... comprobar`
- **Predicción sellada:** `resultados/prueba_secciones_prediccion.json`, commit 7344cd5, antes de lanzar a los lectores.
- **Antes de mirar:** en la tabla de la época, 64 de 65 palabras con signo propio comparten inicial con una vecina; barajadas, 26 de media y 41 como mucho. Tres lectores (modelos de Claude que no
  conocían la tabla ni los signos) recibieron la carta en ortografía actual con trece huecos (`resultados/prueba_secciones_texto.md`) y propusieron hasta tres palabras para cada uno. Sería «sí» si la
  primera propuesta de cada lector cae en la sección del signo más veces que en 20.000 repartos al azar, con p < 0,001; «no», con p ≥ 0,01.
- **Resultado:** **sí.** 17 aciertos de 39 con la primera propuesta, frente a 5,5 de media al azar (p = 0,00025); 26 de 39 contando las tres propuestas, frente a 10,9 (p = 0,00015).
  Los tres dieron con *consejo* como primera propuesta; dos de tres, con *nuestro*, *rey*, *escudo*, *liga*, *consideración* y *castigar*. *Relación* salió en los tres, pero de segunda.
- **Límite:** los huecos los delimitó quien ya tenía valores en la cabeza, y los lectores son de la misma familia de modelos. Avala el conjunto, no cada palabra: *sospecha* no la propuso nadie, y para
  `108:`, que sigue sin leer, no salió ninguna palabra con *d*. *Flaqueza* y *buena* iban ya escritas en el texto que recibieron: no entran en la prueba.
