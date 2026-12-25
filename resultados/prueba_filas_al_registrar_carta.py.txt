"""Lee la transcripción de 1624. La reserva (f. 235v, líneas 21 a 30) solo se devuelve con reserva=True."""
import re
from pathlib import Path
RESERVA = {f"235v.{i}" for i in range(21, 31)}
def lineas(root, reserva=False, v=1):
    out = []
    for l in (Path(root) / f"resultados/transcripcion_v{v}.txt").read_text(encoding="utf-8").splitlines():
        k, t = l.split("\t")
        if (k in RESERVA) == reserva:
            out.append((k, [x.rstrip("?") for x in re.sub(r"#[^#]*(#|$)", " ", t).split() if x != "["]))
    return out
def fila_vocal(s):
    """('s_n', 'a') para «san»; None si no es una sílaba escrita, si va subrayada o si lleva dos puntos."""
    m = re.fullmatch(r"([a-zç]*)([aeiou])([a-z]*)", s)
    return None if not m or not (m[1] or m[3]) else (m[1].replace("ç", "c") + "_" + m[3], m[2])
