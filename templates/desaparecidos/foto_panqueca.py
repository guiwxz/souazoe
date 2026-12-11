"""Prepara a foto da Panqueca para o panqueca.html.

O que chegou foi a gravação de tela (12 s) de um post do @apapet.rs: o vídeo da câmera de segurança de uma casa,
com a Panqueca andando no pátio, e a faixa "PANQUECA ESTÁ PERDIDA" por cima. O quadro usado é o de 10,25 s, em que
ela aparece inteira, de lado, olhando para trás (cara, rabo e as quatro patas à mostra), guardado em
perdidos/panqueca.png com:
  ffmpeg -ss 10.25 -i ScreenRecording_12-11-2026_17-20-42_1.mov -frames:v 1 perdidos/panqueca.png

Aqui sai só um quadrado em volta dela, acima da faixa vermelha e longe do carro e da placa. Como ela tem só
uns 200 px no vídeo, o recorte é ampliado 4x com o EDSR (fiel à imagem: não inventa textura) e reduzido para
1080 px. Sem nenhum outro retoque.

Saída: img/panqueca.jpg (1080x1080).
Precisa de opencv-contrib < 5 num venv temporário (o OpenCV 5 não lê o modelo .pb):
  python -m venv /tmp/venv && /tmp/venv/bin/pip install "opencv-contrib-python-headless<5" pillow
  /tmp/venv/bin/python templates/desaparecidos/foto_panqueca.py
O modelo EDSR_x4.pb (38 MB) é baixado na primeira execução para ~/.cache/edsr/ (fora do projeto).
"""
import urllib.request
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent / "img" / "panqueca.jpg"
MODEL = Path.home() / ".cache" / "edsr" / "EDSR_x4.pb"
MODEL_URL = "https://raw.githubusercontent.com/Saafke/EDSR_Tensorflow/master/models/EDSR_x4.pb"

FOTO = (700, 600, 1100, 1000)  # quadrado em volta dela no quadro (1170x2532), acima da faixa do post


def main():
    if not MODEL.exists():
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(MODEL_URL, MODEL)
    foto = np.array(Image.open(ROOT / "perdidos" / "panqueca.png").convert("RGB").crop(FOTO))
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
