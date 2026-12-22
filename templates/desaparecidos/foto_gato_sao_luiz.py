"""Tira a foto do gato encontrado na São Luiz Gonzaga para o encontrado-gato-sao-luiz.html.

Chegou só o print do Story repostado pelo @cademeupetpf_ (perdidos/gato-sao-luiz.png, 1170x2532): a foto dele
deitado na cama, com o título da arte por cima do alto e a caixa de texto vermelha à direita.
Aqui sai só o retângulo entre a borda esquerda da foto e a caixa de texto, da coberta até o pé da foto
(ele inteiro como está na foto original, que já corta a pata de trás na borda), sem retoque.

Saída: img/gato-sao-luiz.jpg (528x772).
Uso: python3 templates/desaparecidos/foto_gato_sao_luiz.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "gato-sao-luiz.jpg"

FOTO = (32, 980, 560, 1752)


def main():
    foto = Image.open(ROOT / "perdidos" / "gato-sao-luiz.png").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
