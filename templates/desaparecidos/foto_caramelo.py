"""Tira a foto do Caramelo da arte recebida (perdidos/caramelo.png) para o caramelo.html.

A imagem recebida (1170x2532) é o print de um post do @adriana.gonzatti.3 (marcado pelo Instagram como "AI content")
com a arte "Caramelo / Desapareceu em 07/12": a foto dele de curativo à esquerda e, à direita, o nome num adesivo
amarelo e os quadros brancos com a data e o local, colados sobre a PAREDE do fundo, ao lado da orelha e do pescoço.
A faixa vermelha do telefone cobre o pé da foto (as patas sobre o cobertor), e isso fica como está.

Aqui sai o retângulo dele, da orelha esquerda à pata direita. Os pedaços do adesivo e dos quadros que entram no
recorte ficam só sobre a parede lisa, então são apagados com inpaint (só fundo: nada do cachorro é reconstruído).
Saída: img/caramelo.jpg. Uso: python3 -I templates/desaparecidos/foto_caramelo.py (Pillow + opencv-python;
no ambiente remoto, o venv com opencv-contrib-python-headless<5 serve).
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "caramelo.jpg"

FOTO = (0, 496, 785, 1800)      # da orelha esquerda à ponta da orelha direita, acima da faixa vermelha
APAGAR = [                       # em coordenadas do recorte, só sobre a parede e o cobertor
    (680, 150, 785, 905),        # adesivo "Caramelo" + quadros da data e do local
    (752, 870, 785, 1180),       # começo das letras do "Por favor, nos ajude a encontrá-lo!"
]


def main():
    foto = np.array(Image.open(ROOT / "perdidos" / "caramelo.png").convert("RGB").crop(FOTO))
    mask = np.zeros(foto.shape[:2], np.uint8)
    for x0, y0, x1, y1 in APAGAR:
        mask[y0:y1, x0:x1] = 255
    foto = cv2.inpaint(foto, mask, 9, cv2.INPAINT_TELEA)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(foto).save(OUT, quality=95)
    print(OUT, foto.shape[1::-1])


if __name__ == "__main__":
    main()
