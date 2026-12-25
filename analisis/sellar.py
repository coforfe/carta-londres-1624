"""Sella una predicción: python3 -I analisis/sellar.py . <nombre> <json con el texto> archivos... (no reescribe)"""
import sys, json, hashlib, datetime, shutil
from pathlib import Path
R, nom, d = Path(sys.argv[1]), sys.argv[2], json.loads(sys.argv[3])
d["registrada"] = datetime.datetime.now().isoformat(timespec="seconds")
d["huellas"] = {a: hashlib.sha256((R/a).read_bytes()).hexdigest() for a in sys.argv[4:]}
p = R/f"resultados/{nom}_prediccion.json"
with open(p, "x", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, indent=1)
(R/f"resultados/{nom}_prediccion.sha256").write_text(hashlib.sha256(p.read_bytes()).hexdigest() + f"  resultados/{nom}_prediccion.json\n")
for a in sys.argv[4:]:
    if a.endswith(".py"): shutil.copy(R/a, R/f"resultados/{nom}_al_registrar_{Path(a).name}.txt")
print(p, "sellada")
