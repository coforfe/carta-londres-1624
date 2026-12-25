"""Tabla de la carta de 1624, CERRADA antes de abrir la reserva (f. 235v, líneas 21 a 30). No se cambia: las correcciones van en otra versión.
u y v son la misma letra. Lo que no está en FILAS ni en SUELTOS queda sin leer."""
import re
FILAS = {"s_n": "l", "_l": "r", "_n": "d", "l_n": "t", "h_": "s", "fr_": "s", "x_r": "p", "t_": "m", "_d": "n", "z_": "g", "z_n": "y", "c_r": "f"}
LETRAS = {"a": "6 7 8 D", "e": "9 10 11", "i": "16 17 19", "o": "24 50", "u": "20 30 62", "b": "p- C", "c": "q- G", "d": "12 13", "g": "ę", "h": "7+ 15", "j": "fa", "l": "v",
          "m": "70", "n": "f z", "p": "XX", "q": "32 84 xa 37^", "r": "36 xo", "s": "37 A xu fuz", "t": "75", "y": "4+ 27", "z": "52"}
SILABAS = {"ca": "92", "co": "95", "ci": "94", "es": "98 je", "as": "97", "os": "ja", "al": "xe", "ma": "hun", "no": "29", "yo": "4", "fe": "ce", "que": "glu", "otro": "220 220:", "mo": "228", "ber": "288", "qu": "73",
           "llo": "40~", "re": "e", "be": "71", "to": "61"}
SUELTOS = {s: v for d in (LETRAS, SILABAS) for v, l in d.items() for s in l.split()}
def valor(s):
    if s in SUELTOS: return SUELTOS[s]
    m = re.fullmatch(r"([a-zç]*)([aeiou])([a-z]*)", s)
    if m and (m[1] or m[3]):
        c = FILAS.get(m[1].replace("ç", "c") + "_" + m[3])
        if c: return c + m[2]
    return None
