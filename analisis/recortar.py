"""Extrae la imagen de cada PDF y recorta franjas ampliadas de las zonas con cifra. Uso: python3 -I analisis/recortar.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageOps
R = pathlib.Path(sys.argv[1]); out = R/'datos/derivados/franjas'; out.mkdir(parents=True, exist_ok=True)
# página: (imagen, x0, x1, y0, y1, n.º de franjas) en píxeles de la imagen original
Z = {'235r': (238, 1205, 1885, 740, 1400, 5), '235v': (239, 355, 985, 130, 1385, 10),
     '236r': (239, 1200, 1890, 130, 340, 2), '236rb': (239, 1200, 1890, 615, 800, 2), '236v': (240, 355, 985, 205, 425, 2)}
for pag, (n, x0, x1, y0, y1, k) in Z.items():
    d = pymupdf.open(R/f'datos/raw/bne_mss9373_img{n}.pdf'); im = d.extract_image(d[0].get_images()[0][0])
    a = Image.open(io.BytesIO(im['image'])).convert('L')
    h = (y1-y0)/k
    for i in range(k):
        c = a.crop((x0, int(y0+i*h-14), x1, int(y0+(i+1)*h+14)))
        c = ImageOps.autocontrast(c, cutoff=1).resize((c.width*5//2, c.height*5//2), Image.LANCZOS)
        c.save(out/f'{pag}_{i+1:02d}.png')
        print(pag, i+1, c.size)
