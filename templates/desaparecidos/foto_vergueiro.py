"""Prepara a foto do cachorro encontrado perto do banhado da Vergueiro para o encontrado-vergueiro.html.

Recebido por direct: duas fotos 1170x1560 dele no calçamento de pedra.
  perdidos/vergueiro-1.jpeg  ele de perto, de lado, olhando para a direita: é a foto do aviso
  perdidos/vergueiro-2.jpeg  ele de longe, de costas, com o carro e um homem ao fundo (não usada)

Só recorte, sem retoque: das orelhas às patas, com a sombra, na proporção da polaroide (900x1100).
Uso: python3 templates/desaparecidos/foto_vergueiro.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
IMG = Path(__file__).resolve().parent / "img"

FOTO = (110, 310, 1010, 1410)  # o cão vai de x 265 a 790 e de y 400 (orelha) a 1260 (patas)


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    foto = Image.open(ROOT / "perdidos" / "vergueiro-1.jpeg").convert("RGB").crop(FOTO)
    foto.save(IMG / "vergueiro.jpg", quality=93)
    print(IMG / "vergueiro.jpg", foto.size)


if __name__ == "__main__":
    main()
