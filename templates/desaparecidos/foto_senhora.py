"""Tira a foto da filhote "Senhora" para o senhora.html.

Chegaram o print do Story da tutora (perdidos/senhora-story.png, montagem de 4 fotos com o texto por cima) e
três fotos originais (perdidos/senhora-1..3.jpg, 720x1280). A usada é a senhora-2.jpg: ela sentada numa cadeira,
de corpo inteiro e de frente (a mão de quem fez a foto segura o queixo dela, como na foto original).
Aqui sai só um retângulo em volta dela, sem retoque.

Saída: img/senhora.jpg (680x940).
Uso: python3 templates/desaparecidos/foto_senhora.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "senhora.jpg"

FOTO = (20, 170, 700, 1110)  # das orelhas às patas, com o assento da cadeira embaixo


def main():
    foto = Image.open(ROOT / "perdidos" / "senhora-2.jpg").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
