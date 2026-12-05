"""Prepara as fotos da Martha (cachorrinha encontrada) para o encontrado-martha.html.

A imagem recebida é o print (1170x2532) de um post do @cademeupetpf_, com a arte "CACHORRINHA PERDIDA":
a foto principal dela em pé na calçada, uma segunda foto (de costas) colada por cima do canto de baixo
e um círculo com o detalhe da faixinha rosa escrita "MARTHA".

A foto principal sai do retângulo entre a faixa do título e a borda de cima da segunda foto, que esconde
a pata da frente: essa parte não é reconstruída (só o que foi enviado). O detalhe sai de dentro do círculo
da própria arte. Só recorte, sem retoque.

Saída: img/martha.jpg (foto principal) e img/martha-faixa.jpg (detalhe quadrado da faixa com o nome).
Uso: python3 templates/desaparecidos/foto_martha.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
IMG = Path(__file__).resolve().parent / "img"

FOTO = (40, 695, 580, 1218)      # abaixo do "PERDIDA", acima da segunda foto, antes do degradê branco do texto
FAIXA = (982, 1226, 1142, 1386)  # quadrado do círculo do detalhe (os cantos somem no círculo do template)


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    arte = Image.open(ROOT / "perdidos" / "martha.png").convert("RGB")
    arte.crop(FOTO).save(IMG / "martha.jpg", quality=95)
    arte.crop(FAIXA).save(IMG / "martha-faixa.jpg", quality=95)
    print(IMG / "martha.jpg", IMG / "martha-faixa.jpg")


if __name__ == "__main__":
    main()
