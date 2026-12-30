"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras_1624.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageDraw, ImageFont
R = pathlib.Path(sys.argv[1]); out = R/'docs/img'; out.mkdir(parents=True, exist_ok=True)
F = lambda t: ImageFont.truetype(pymupdf.__file__ and '/System/Library/Fonts/Supplemental/Georgia Bold.ttf', t)
def pagina(n):
    d = pymupdf.open(R/f'datos/raw/bne_mss9373_img{n}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('RGB')
def linea(nombre, n, x0, y0, x1, y1, valores, k=3.2):
    c = pagina(n).crop((x0, y0, x1, y1)); c = c.resize((int(c.width*k), int(c.height*k)), Image.LANCZOS); S = Image.new('RGB', (c.width, c.height+60), 'white'); S.paste(c, (0, 0)); d = ImageDraw.Draw(S)
    for x, v in valores: d.text((x, c.height+28), v, fill=(190, 20, 20), font=F(38), anchor='mm')
    S.save(out/nombre, quality=88); print(nombre, S.size)
linea('clave_sin_medios.jpg', 239, 345, 1152, 965, 1198, [(125,'si'),(215,'n'),(330,'me'),(445,'di'),(565,'os'),(740,'pa'),(895,'ra'),(1035,'de'),(1145,'fe'),(1240,'n'),(1350,'d'),(1455,'e'),(1560,'r'),(1690,'se'),(1800,'y'),(1925,'no')])
linea('clave_pusilanimidad.jpg', 239, 1200, 260, 1890, 304, [(90,'si'),(215,'la'),(345,'ni'),(470,'mi'),(600,'da'),(695,'d'),(825,'o'),(920,'fe'),(1040,'n'),(1170,'si'),(1275,'u'),(1405,'a')])
linea('clave_atrevimiento.jpg', 239, 1200, 303, 1890, 347, [(90,'i'),(180,'n'),(265,'g'),(370,'ra'),(500,'ti'),(690,'tu'),(840,'d'),(1040,'ya'),(1200,'t'),(1310,'re'),(1450,'u'),(1580,'i'),(1700,'mi'),(1790,'e'),(1855,'n'),(1960,'lo')])
a = pagina(238).crop((1190, 640, 1890, 960)); d = ImageDraw.Draw(a); d.rectangle((8, 108, 690, 222), outline=(200, 20, 20), width=3); a.resize((1400, 640), Image.LANCZOS).save(out/'de_claro_a_cifra.jpg', quality=88)
def dos(nombre, partes):
    I = []
    for i, (n, caja, v) in enumerate(partes): linea(f'_t{i}.jpg', n, *caja, v); I.append(Image.open(out/f'_t{i}.jpg').copy()); (out/f'_t{i}.jpg').unlink()
    S = Image.new('RGB', (max(i.width for i in I), sum(i.height for i in I)+14), 'white'); y = 0
    for i in I: S.paste(i, (0, y)); y += i.height+14
    S.save(out/nombre, quality=88); print(nombre, S.size)
dos('clave_no_quiera_dios.jpg', [(239, (345, 750, 965, 794), [(180,'fuerza'),(285,'s'),(405,'no'),(590,'qui'),(755,'era'),(905,'Dios'),(1090,'que'),(1210,'yo'),(1330,'l'),(1430,'le'),(1560,'u'),(1665,'e'),(1770,'so'),(1870,'b'),(1945,'re')]),
 (239, (345, 791, 965, 838), [(195,'ombro'),(355,'s'),(525,'el'),(660,'pe'),(770,'so'),(915,'de'),(1035,'a'),(1200,'conseja'),(1380,'r'),(1530,'u'),(1645,'na'),(1780,'guerra'),(1925,'que')])])
