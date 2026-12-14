"""Recorta a Zoe da foto do "Dia de kécheee" (print de um Story da creche: ela em pé nas patas de trás,
de laço verde e laranja na coleira) para o convite do aniversário (index.html).

O print tem só 512x911 px: a foto é ampliada 4x com o EDSR (super-resolução do OpenCV, fiel à foto) e o
rembg (isnet-general-use) separa a Zoe da grama. O texto do Story fica no fundo e sai junto com ele.
Atrás da cabeça dela há outro cachorro preto: fica só o maior pedaço do recorte e, acima da linha
das orelhas, só o que é dela (o outro cachorro é apagado por uma máscara à mão, ver OUTRO).

Saída: img/zoe-laco.png (RGBA, cortado rente à Zoe).

Fonte: drive/creche/dia-de-creche-laco.webp (mídia bruta, fora do git).
Precisa de rembg + opencv-contrib num venv temporário (não estão instalados globalmente):
  python -m venv /tmp/venv && /tmp/venv/bin/pip install "rembg[cpu]" opencv-contrib-python-headless
  /tmp/venv/bin/python templates/convite/recorte.py
O modelo EDSR_x4.pb é baixado na primeira execução para ~/.cache/edsr/ (fora do projeto).
"""
import urllib.request
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from rembg import new_session, remove

ROOT = Path(__file__).resolve().parent.parent.parent
SRC = ROOT / "drive" / "creche" / "dia-de-creche-laco.webp"
OUT = Path(__file__).resolve().parent / "img" / "zoe-laco.png"
MODEL = Path.home() / ".cache" / "edsr" / "EDSR_x4.pb"
MODEL_URL = "https://github.com/Saafke/EDSR_Tensorflow/raw/master/models/EDSR_x4.pb"
BRUTO = ROOT / "drive" / "creche" / "_recorte-bruto.png"   # cache do EDSR + rembg (lento na CPU), fora do git

# linha logo acima da cabeça e das orelhas dela (em px do print de 512x911): o que fica acima é o outro cachorro
OUTRO = [(0, 262), (30, 254), (65, 250), (90, 240), (110, 228), (140, 222), (190, 221), (215, 226),
         (240, 236), (262, 246), (290, 252), (320, 262), (512, 262), (512, 0), (0, 0)]


def main():
    if BRUTO.exists():
        cut = np.array(Image.open(BRUTO).convert("RGBA"))
    else:
        if not MODEL.exists():   # (se o urllib levar 403, baixar com curl de raw.githubusercontent.com)
            MODEL.parent.mkdir(parents=True, exist_ok=True)
            urllib.request.urlretrieve(MODEL_URL, MODEL)
        foto = np.array(Image.open(SRC).convert("RGB"))
        sr = cv2.dnn_superres.DnnSuperResImpl_create()
        sr.readModel(str(MODEL))
        sr.setModel("edsr", 4)
        grande = sr.upsample(foto[..., ::-1])[..., ::-1]
        cut = np.array(remove(Image.fromarray(grande), session=new_session("isnet-general-use")))
        Image.fromarray(cut).save(BRUTO)

    a = cut[..., 3].astype(np.float32) / 255
    # apaga o outro cachorro (acima da linha da cabeça), com a borda suave
    outro = np.zeros(a.shape, np.uint8)
    cv2.fillPoly(outro, [np.array([(x * 4, y * 4) for x, y in OUTRO], np.int32)], 1)
    outro = cv2.GaussianBlur(outro.astype(np.float32), (0, 0), 3)
    a = a * (1 - outro)
    # alfa mais firme, só o maior pedaço, sem os fiapos e ~1,5 px (do print) para dentro da borda
    a = np.clip((a - .25) / .55, 0, 1)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8))
    maior = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    keep = cv2.dilate((lab == maior).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    a = a * keep
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    a = cv2.erode(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    a = cv2.GaussianBlur(a, (0, 0), 2)

    # na borda semitransparente, a cor vem do pelo de dentro (não da grama que ficou por trás)
    miolo = (a > .99).astype(np.float32)
    rgb = cut[..., :3].astype(np.float32)
    preenche = cv2.GaussianBlur(rgb * miolo[..., None], (0, 0), 6) / np.maximum(
        cv2.GaussianBlur(miolo, (0, 0), 6)[..., None], 1e-4)
    rgb = np.where(((a > 0) & (miolo == 0))[..., None], preenche, rgb)

    out = np.dstack([rgb.clip(0, 255).astype(np.uint8), (a * 255).astype(np.uint8)])
    im = Image.fromarray(out, "RGBA")
    im = im.crop(im.getbbox())
    im.save(OUT)
    print(OUT, im.size)


if __name__ == "__main__":
    main()
