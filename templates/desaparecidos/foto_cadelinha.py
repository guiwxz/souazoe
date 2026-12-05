"""Tira a foto da cadelinha (sem nome na arte) do print do Story recebido para o cadelinha.html.

A imagem recebida (perdidos/cadelinha-fugiu.png, 1170x2532) é o print de um Story do @cademeupetpf_ repostando
a arte "CADELINHA FUGIU! / PASSO FUNDO", com a foto dela entre a faixa do título e a do telefone, dentro de uma
moldura vermelha. Aqui sai só o miolo da foto, sem a moldura. Só recorte, sem retoque (nem o objeto azul no canto
de cima, nem o pontinho vermelho no piso), salvo em PNG para não passar por outra compressão JPEG.

Saída: img/cadelinha.png (729x932).
Uso: python3 templates/desaparecidos/foto_cadelinha.py  (só precisa do Pillow)
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "cadelinha.png"

FOTO = (201, 694, 930, 1626)  # dentro da moldura vermelha, 2 px para dentro da borda


def main():
    foto = Image.open(ROOT / "perdidos" / "cadelinha-fugiu.png").convert("RGB").crop(FOTO)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    foto.save(OUT)
    print(OUT, foto.size)


if __name__ == "__main__":
    main()
