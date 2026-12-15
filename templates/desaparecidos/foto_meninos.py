"""Tira a foto dos dois cachorros encontrados do print do post do @cademeupetpf_ para o encontrado-meninos.html.

A imagem recebida (perdidos/meninos.png, 1170x2532) é o print do post "Alguém reconhece esses meninos?": a foto
dos dois soltos numa rua de paralelepípedo. Aqui sai só um retângulo em volta deles (sem o carro lá no fundo e
sem a interface do Instagram). Só recorte, sem retoque.

Saída: img/meninos.jpg (640x660).
Uso: python3 templates/desaparecidos/foto_meninos.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "meninos.jpg"

FOTO = (230, 620, 870, 1280)  # os dois inteiros, das orelhas às patas, com um respiro de rua em volta


def main():
    foto = Image.open(ROOT / "perdidos" / "meninos.png").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
