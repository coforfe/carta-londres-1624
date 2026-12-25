"""Prueba 1: ¿sirve en la carta de 1624 la clave de Coloma de 1622, tal como está?
Uso: python3 -I analisis/prueba_clave1622.py . calibrar | comprobar
Medida: verosimilitud media por letra (trigramas del Quijote) del texto que da la clave en las líneas NO reservadas.
Control: 1000 claves con los mismos valores barajados entre signos de la misma clase (números, letras sueltas, sílabas).
Las palabras de código (valores en mayúsculas) no puntúan. Las líneas reservadas ni se leen."""
import sys, re, json, random, math, collections, pathlib, unicodedata
R = pathlib.Path(sys.argv[1]); fase = sys.argv[2]; SEED = 20281001; NC = 1000
RESERVA = {f'235v.{i}' for i in range(21, 31)}
QUIJOTE = pathlib.Path(__file__).resolve().parents[1]/'datos/referencia/pg2000_es_quijote.txt'
def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', 'n')); s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
def clave():
    K = {}
    for l in open(R/'datos/raw/coloma1622/key.tsv', encoding='utf-8'):
        if l.startswith('#') or l.startswith('token\t'): continue
        c = l.rstrip('\n').split('\t'); t, v = c[0], (c[1] if len(c) > 1 else '')
        if v and not (v.upper() == v and re.search('[A-ZÑ]', v)) and norm(v): K[t] = norm(v)
    return K
def carta():
    out = []
    for l in open(R/'resultados/transcripcion_v1.txt', encoding='utf-8'):
        k, t = l.rstrip('\n').split('\t')
        if k in RESERVA: continue
        t = re.sub(r'#[^#]*(#|$)', '', t); out.append([x for x in t.split() if x != '[' and not x.endswith('?')])
    return out
def pasa(t, sa):   # notación de la carta -> notación de la clave; nada más
    if sa and t == 'ja': return 'sa'
    if t.startswith('_'): return t
    return {'4+': '+4'}.get(t, t)
def modelo():
    t = QUIJOTE.read_text(encoding='utf-8'); n = len(t); g = collections.Counter(); b = collections.Counter()
    s = norm(t[n//2:int(n*.95)])
    for i in range(len(s)-2): g[s[i:i+3]] += 1; b[s[i:i+2]] += 1
    return (lambda x: math.log((g[x]+.1)/(b[x[:2]]+2.6))), norm(t[n//10:n//2])
def clase(t): return 0 if re.search(r'\d', t) else 1 if len(t.strip('_')) == 1 else 2
def puntua(L, K, lp):
    s = n = 0
    for li in L:
        r = ''
        for t in li + [None]:
            if t in K: r += K[t]
            else:
                for i in range(len(r)-2): s += lp(r[i:i+3]); n += 1
                r = ''
    return s/n if n else -99., n
def baraja(K, r):
    P = {}
    for c in (0, 1, 2):
        ks = sorted(k for k in K if clase(k) == c); vs = [K[k] for k in ks]; r.shuffle(vs); P.update(zip(ks, vs))
    return P
def prueba(L, K, lp, r, nc):
    o, n = puntua(L, K, lp); c = [puntua(L, baraja(K, r), lp)[0] for _ in range(nc)]
    m = sum(c)/nc; d = (sum((x-m)**2 for x in c)/nc)**.5
    return dict(medida=round(o, 4), trigramas=n, media_control=round(m, 4), z=round((o-m)/d, 2), p=(1+sum(x >= o for x in c))/(nc+1))
def cifra(txt, ini, L, K, r, cob):   # castellano cifrado con la clave, misma forma de líneas y misma cobertura que la carta
    inv = collections.defaultdict(list)
    for k in sorted(K): inv[K[k]].append(k)
    out = []; i = ini
    for li in L:
        o = []
        while len(o) < len(li):
            for a in (4, 3, 2, 1):
                if txt[i:i+a] in inv and (a > 1 or r.random() < .9): break
            else: i += 1; continue
            s = r.choice(inv[txt[i:i+a]]); i += a; o.append(s if r.random() < cob else '¿')
        out.append(o)
    return out
r = random.Random(SEED); K = clave(); L0 = carta(); lp, ctl = modelo()
if fase == 'calibrar':
    # Solo se mira cuántos signos de la carta existen en la clave, no qué texto sale.
    cob = {}
    for sa in (0, 1):
        T = [pasa(t, sa) for l in L0 for t in l]; cob[sa] = sum(t in K for t in T)/len(T)
    pos = [prueba(cifra(ctl, r.randrange(len(ctl)-9000), L0, K, r, cob[0]), K, lp, r, 200) for _ in range(40)]
    neg = [prueba(cifra(ctl, r.randrange(len(ctl)-9000), L0, baraja(K, r), r, cob[0]), K, lp, r, 200) for _ in range(40)]
    f = lambda X: dict(pasan=sum(x['p'] <= .01 for x in X), de=len(X), z_min=min(x['z'] for x in X), z_med=sorted(x['z'] for x in X)[len(X)//2], z_max=max(x['z'] for x in X))
    res = dict(valores_clave=len(K), signos_no_reservados=sum(map(len, L0)), cobertura_sin_sa=round(cob[0], 3), cobertura_ja_es_sa=round(cob[1], 3), control_positivo=f(pos), control_negativo=f(neg))
else:
    res = {('ja=sa' if sa else 'literal'): prueba([[pasa(t, sa) for t in l] for l in L0], K, lp, r, NC) for sa in (0, 1)}
p = R/f'resultados/prueba_clave1622_{fase}.json'; assert not p.exists(), p
p.write_text(json.dumps(res, ensure_ascii=False, indent=1)); print(json.dumps(res, ensure_ascii=False, indent=1))
