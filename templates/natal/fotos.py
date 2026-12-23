"""Fotos dos Stories "O Natal da Zoe" (24/12) → templates/natal/img/. Fonte: drive/Zoe archives/ (HEIC convertidos para .jpg
com pillow-heif). Só recorte 9:16 e redimensionamento.
Uso: python templates/natal/fotos.py
"""
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parents[2]
AR = RAIZ / 'drive' / 'Zoe archives'
OUT = Path(__file__).resolve().parent / 'img'
FOTOS = {  # nome: (arquivo, centro x do recorte 9:16 em px da foto original; None = foto inteira em 1080x1440, presa embaixo do Story)
    'janela.jpg': ('IMG_0231.jpg', None),   # 1 · sentada na janela com as luzinhas
    'arvore.jpg': ('IMG_0094.jpg', None),   # 2 · ao lado da árvore com o kit de Natal
    'almofada.jpg': ('IMG_0259.jpg', 1610), # 3 · feliz na almofada de arvorezinhas
}
OUT.mkdir(exist_ok=True)
for nome, (src, cx) in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(AR / src)).convert('RGB')
    w, h = im.size
    if cx is None:
        im.resize((1080, 1440), Image.LANCZOS).save(OUT / nome, quality=90)
        print(nome, 'inteira')
        continue
    cw = round(h * 9 / 16)
    x0 = min(max(cx - cw // 2, 0), w - cw)
    im = im.crop((x0, 0, x0 + cw, h)).resize((1080, 1920), Image.LANCZOS)
    im.save(OUT / nome, quality=90)
    print(nome, x0)
