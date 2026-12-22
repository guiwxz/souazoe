"""Fotos do carrossel 7 (Hipertermia: o calor e os cães e gatos) → carrossel/img/carrossel7/. Fonte: drive/Zoe archives/.
Só recorte e redimensionamento.
Uso: python carrossel/fotos_carrossel7.py
"""
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parents[1]
AR = RAIZ / 'drive' / 'Zoe archives'
OUT = RAIZ / 'carrossel' / 'img' / 'carrossel7'
FOTOS = {
    'capa.jpg': (AR / 'FAD3CEB5-BF33-46E8-89FD-C883573B31B5.JPG', (0, 1000, 2160, 3700)),  # capa: de barriga pra cima na caminha, "derretida"
    'sofa.jpg': (AR / '457CAE67-0409-48EF-9A47-8DFBA31DDB23.JPG', (0, 1150, 2160, 3150)),  # card 8: deitada no sofá, dentro de casa
    'fresquinho.jpg': (AR / '1CFCE456-0954-4F99-8BA4-5AB014EE8009.JPG', (500, 0, 3840, 2000)),  # fechamento: dormindo agarrada nas pelúcias
}
OUT.mkdir(parents=True, exist_ok=True)
for nome, (src, box) in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if box:
        im = im.crop(box)
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(OUT / nome, quality=90)
    print(nome, im.size)
