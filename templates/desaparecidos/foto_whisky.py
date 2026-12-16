"""Tira a foto do Whisky para o whisky.html.

Chegaram o print do Story com a arte de "DESAPARECIDO" (perdidos/whisky.png) e a foto original dele
(perdidos/whisky.jpg, 810x1080): sentado no banco do carro, de lenço azul, de corpo inteiro e de frente.
Aqui sai só um retângulo em volta dele (das orelhas às patas, com o rabo), sem retoque.

Saída: img/whisky.jpg (660x860).
Uso: python3 templates/desaparecidos/foto_whisky.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "whisky.jpg"

FOTO = (80, 220, 740, 1080)


def main():
    foto = Image.open(ROOT / "perdidos" / "whisky.jpg").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
