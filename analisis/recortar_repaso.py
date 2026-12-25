"""Recortes a mayor aumento (x3,2) para el repaso de la transcripción: unas dos o tres líneas por imagen, con solape. Uso: python3 -I analisis/recortar_repaso.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageOps
R = pathlib.Path(sys.argv[1]); out = R/'datos/derivados/repaso'; out.mkdir(parents=True, exist_ok=True)
Z = {'235r': (238, 1205, 1885, 740, 1400, 6), '235v': (239, 345, 995, 125, 1390, 12), '236r': (239, 1200, 1890, 130, 340, 2), '236rb': (239, 1200, 1890, 615, 800, 2), '236v': (240, 345, 995, 205, 425, 2)}
for pag, (n, x0, x1, y0, y1, k) in Z.items():
    d = pymupdf.open(R/f'datos/raw/bne_mss9373_img{n}.pdf'); a = Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('L'); h = (y1-y0)/k
    for i in range(k):
        c = a.crop((x0, int(y0+i*h-12), x1, int(y0+(i+1)*h+12))); c = ImageOps.autocontrast(c, cutoff=1); c = c.resize((int(c.width*3.2), int(c.height*3.2)), Image.LANCZOS); c.save(out/f'{pag}_{i+1:02d}.png')
print(len(list(out.iterdir())))
