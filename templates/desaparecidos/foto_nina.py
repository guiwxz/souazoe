"""Tira a foto da Nina do print do Story recebido (perdidos/nina.png, 1170x2532) para o nina.html.

A foto do Story vai de y 142 a ~2220, mas a caixa de texto da tutora cobre o alto (até y 810).
Aqui sai só a parte de baixo dela, sem nada por cima: a gata inteira como foi enviada, sem retoque,
com a margem só para fugir dos cantos arredondados do Story. Reduzida para 1080 px de largura.

Saída: img/nina.jpg (1080x1260).
Uso: python3 templates/desaparecidos/foto_nina.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "nina.jpg"

FOTO = (0, 820, 1170, 2185)  # abaixo da caixa de texto, acima dos cantos arredondados


def main():
    foto = Image.open(ROOT / "perdidos" / "nina.png").convert("RGB").crop(FOTO)
    foto = foto.resize((1080, round(foto.height * 1080 / foto.width)), Image.LANCZOS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=93)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
