"""Tira a foto do cachorro perdido perto do Zaffari do Annes para o encontrado-zaffari-annes.html.

Chegou uma foto só (perdidos/zaffari-annes.jpeg, 1200x1600): ele na calçada, embaixo, na frente de um prédio, de cone
e roupinha. Aqui sai só um retângulo em volta dele (a foto original já corta o focinho embaixo), sem retoque.
A fachada do prédio não entra: se precisar mostrar onde ele está, vai num Story separado.

Saída: img/zaffari-annes.jpg (440x350).
Uso: python3 templates/desaparecidos/foto_zaffari_annes.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "zaffari-annes.jpg"

FOTO = (440, 1250, 880, 1600)


def main():
    foto = Image.open(ROOT / "perdidos" / "zaffari-annes.jpeg").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT, quality=95)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
