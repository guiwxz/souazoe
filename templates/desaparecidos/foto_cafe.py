"""Prepara a foto do Café (gato preto) para o cafe.html.

A imagem recebida (perdidos/cafe.png, 1170x2532) é o print de um Story repostando o cartaz "PROCURA-SE! /
GATO DESAPARECIDO" do @thimalk, com quatro fotos dele. Aqui sai só a de baixo à esquerda (ele deitado na grama,
de corpo inteiro e com os olhos verdes à mostra), sem a borda branca do cartaz. As outras ficam de fora:
uma foto por arte.

A foto tem só 376x289 px no print, então é ampliada 4x com o EDSR (super-resolução do OpenCV, fiel à foto:
não inventa textura) e reduzida para 1080 px de largura. Sem nenhum outro retoque.

Saída: img/cafe.jpg (1080 px de largura).

Precisa de opencv-contrib num venv temporário (não está instalado globalmente):
  python -m venv /tmp/venv && /tmp/venv/bin/pip install "opencv-contrib-python-headless<5" pillow
  /tmp/venv/bin/python templates/desaparecidos/foto_cafe.py
O modelo EDSR_x4.pb (38 MB) é baixado na primeira execução para ~/.cache/edsr/ (fora do projeto).
"""
import urllib.request
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "cafe.jpg"
MODEL = Path.home() / ".cache" / "edsr" / "EDSR_x4.pb"
MODEL_URL = "https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb"

FOTO = (192, 834, 568, 1123)  # a foto de baixo à esquerda do cartaz, 2 px para dentro da borda branca


def main():
    if not MODEL.exists():
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(MODEL_URL, MODEL)
    foto = np.array(Image.open(ROOT / "perdidos" / "cafe.png").convert("RGB").crop(FOTO))
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(str(MODEL))
    sr.setModel("edsr", 4)
    grande = sr.upsample(np.ascontiguousarray(foto[..., ::-1]))[..., ::-1]   # o OpenCV trabalha em BGR
    im = Image.fromarray(np.ascontiguousarray(grande))
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    im.save(OUT, quality=93)
    print(OUT, im.size)


if __name__ == "__main__":
    main()
