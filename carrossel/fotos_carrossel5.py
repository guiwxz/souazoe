"""Fotos do carrossel 5 (Dezembro Verde) → carrossel/img/carrossel5/. Fontes: drive/Zoe archives/ e drive/dia da adoção/.
Os HEIC precisam estar convertidos para .jpg antes (pillow-heif). Só recorte e redimensionamento.
Uso: python carrossel/fotos_carrossel5.py
"""
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parents[1]
AR, AD = RAIZ / 'drive' / 'Zoe archives', RAIZ / 'drive' / 'dia da adoção'
OUT = RAIZ / 'carrossel' / 'img' / 'carrossel5'
FOTOS = {
    'janela.jpg': (AR / '37366651-E640-4034-8579-CCA01ADD3D62.JPG', (0, 300, 2160, 3500)),   # capa: olhando a cidade pela janela
    'resgate.jpg': (AD / 'foto envida por quem havia resgatado ela.JPG', None),                  # card 2: a foto de quem a resgatou
    'cama.jpg': (AR / 'IMG_8580.jpg', (0, 1000, 3024, 4032)),                                    # fechamento: na cama, em casa
}
for nome, (src, box) in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if box:
        im = im.crop(box)
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(OUT / nome, quality=90)
    print(nome, im.size)
