"""Tira a foto do Leko para o leko.html.

Chegaram três prints do post do @projetosocialventosdosul (perdidos/leko-1..3.jpeg, 1170x2532): a arte "LEKO FUGIU HOJE"
(leko-1) e as fotos 2/3 e 3/3 do carrossel. A usada é a 2/3 (leko-2): ele em pé na porta, de corpo inteiro e de frente,
sem nada da arte por cima. Aqui sai só um retângulo em volta dele (longe do "2/3" do canto e do ícone de som), sem retoque.

Saída: img/leko.jpg (987x1006).
Uso: python3 templates/desaparecidos/foto_leko.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "leko.jpg"

FOTO = (25, 272, 1012, 1278)


def main():
    foto = Image.open(ROOT / "perdidos" / "leko-2.jpeg").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
