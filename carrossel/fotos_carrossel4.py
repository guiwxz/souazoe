"""Fotos do carrossel 4 ("O que a gente fez quando eu cheguei") → carrossel/img/carrossel4/.

Fontes: drive/dia da adoção/ e drive/Zoe archives/ (banco de fotos atuais da Zoe). Só recorte e redimensionamento.
Uso: python carrossel/fotos_carrossel4.py
"""
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parents[1]
AD, AR = RAIZ / 'drive' / 'dia da adoção', RAIZ / 'drive' / 'Zoe archives'
OUT = RAIZ / 'carrossel' / 'img' / 'carrossel4'
FOTOS = {  # nome: (origem, recorte (x0, y0, x1, y1) em px do original ou None)
    'capa.jpg': (AD / 'BB8512C3-A423-4464-B3CB-4681C07CCE9E.JPG', None),
    'cercadinho.jpg': (AD / 'PHOTO-2024-12-27-10-12-54.jpg', (0, 400, 900, 960)),  # 27/12/2024, no cercadinho
    'caixinha-filhote.jpg': (AR / '6A3F4369-90F8-438D-929E-EAA92DBD9E9B.JPG', (560, 1050, 2090, 2380)),
    'cadeira.jpg': (AR / 'IMG_8651.JPG', (210, 1450, 2810, 2894)),  # card final: dormindo na cadeira do escritório
    'caixinha-escritorio.jpg': (AR / 'FAD3CEB5-BF33-46E8-89FD-C883573B31B5.JPG', (230, 1150, 2060, 2560)),
}
for nome, (src, box) in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if box:
        im = im.crop(box)
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(OUT / nome, quality=90)
    print(nome, im.size)
