"""Transcripción v3 = v2 con los cambios de abajo, vistos en la foto (ampliada 4 a 6 veces). La v1 y la v2 no se tocan.
Uso: python3 -I analisis/repasar_v3.py ."""
import sys
from pathlib import Path
R = Path(sys.argv[1]); T = [l.split("\t") for l in (R/"resultados/transcripcion_v2.txt").read_text(encoding="utf-8").splitlines()]
# (línea, signo v2, signo v3, motivo)
CAMBIOS = [
 ("235v.14", "q-", "9-", "No es la «q» rayada de «creo» o «clero»: es un 9 con raya. En las cartas de Santa Cruz ese signo es la «i/j» de «Juan»"),
 ("235v.20", "q-", "9-", "Igual que en 235v.14"),
 ("235v.21", "X+o?", "XX", "Es la «x» con lazo, como en 235v.18 y 19, con el trazo final más enroscado"),
 ("235v.29", "78^", "78ø", "La marca de encima es un óvalo cruzado, no el lazo de 37^, f^ y 95^. En las cartas de Santa Cruz el óvalo cruzado anula el signo"),
 ("236r.7", "9^", "9ø", "Igual que en 235v.29"),
 ("235v.22", "6\"", "6oo", "Dos círculos pequeños encima del 6"),
 ("236r.5", "son", "lon", "La primera letra sube como en los otros «lon»; en «son» no sube"),
 ("235v.16", "e?", "el?", "Queda el pie de la «l» en el margen"),
 ("235v.17", "9?", "94?", "Tras el 9 asoma otra cifra. Ha pesado el sentido: «que ci|erto me confieso»"),
 ("235v.20", "pa?", "par?", "Se ve el arranque de otra letra tras la «a»"),
 ("235v.21", "2?", "25?", "Tras el 2 asoma la parte baja de otra cifra"),
 ("235v.30", "21?", "211?", "Se ven dos palos tras el 2; el último, en el borde"),
 ("235v.4", "7?", "75?", "Tras el 7 quedan dos puntos de tinta a la altura del pie de un 5"),
 ("235v.6", "len?", "len", "Se ve el arranque de la «n»"), ("235v.2", "lan?", "lan", "Se ve el arranque de la «n»"),
]
for l, a, b, _ in CAMBIOS:
    f = next(x for x in T if x[0] == l); s = f[1].split(" "); assert s.count(a) == 1, (l, a, s); s[s.index(a)] = b; f[1] = " ".join(s)
with open(R/"resultados/transcripcion_v3.txt", "x", encoding="utf-8") as h: h.write("\n".join("\t".join(x) for x in T) + "\n")
print(len(CAMBIOS), "cambios")
