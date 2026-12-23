"""Fotos dos Stories "O Natal da Zoe" (24/12) → templates/natal/img/. Fonte: drive/Zoe archives/ (HEIC convertidos para .jpg
com pillow-heif). Só recorte 9:16 e redimensionamento.
Uso: python templates/natal/fotos.py
"""
from pathlib import Path
from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parents[2]
AR = RAIZ / 'drive' / 'Zoe archives'
OUT = Path(__file__).resolve().parent / 'img'
FOTOS = {  # nome: (arquivo, modo, parâmetro)
    # 'baixo': foto inteira na largura, sem os N px de cima (teto/janela), presa no pé do Story → a Zoe fica longe do texto
    'janela.jpg': ('IMG_0231.jpg', 'baixo', 420),   # 1 · sentada na janela com as luzinhas
    'arvore.jpg': ('IMG_0094.jpg', 'baixo', 420),   # 2 · ao lado da árvore com o kit de Natal
    # 'quadro': recorte (x0, y0, x1, y1) para a polaroide do Story 3
    'almofada.jpg': ('IMG_0259.jpg', 'quadro', (300, 900, 3024, 3624)),  # 3 · feliz na almofada de arvorezinhas
}
OUT.mkdir(exist_ok=True)
for nome, (src, modo, arg) in FOTOS.items():
    im = ImageOps.exif_transpose(Image.open(AR / src)).convert('RGB')
    w, h = im.size
    if modo == 'baixo':
        im = im.crop((0, arg, w, h))
        im = im.resize((1080, round(1080 * (h - arg) / w)), Image.LANCZOS)
    else:
        im = im.crop(arg).resize((900, 900), Image.LANCZOS)
    im.save(OUT / nome, quality=90)
    print(nome, im.size)
