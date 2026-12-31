"""Capa do Reel 07 "Medo de pedir paz no ano novo" (1080x1920), no padrão da capa_02: quadro em tela cheia, degradê ink
embaixo e frase em Poppins com uma palavra em lilás, dentro da faixa que aparece no recorte 3:4 do perfil (y 240–1680).
Quadro: o olhar de lado da Zoe no close (videos/IMG_0525.mov, 22,2 s). O texto fica no peito dela, fora do rosto.
Uso: python3 editor/capa_07.py
"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "videos" / "IMG_0525.mov"
FRAME = ROOT / "videos" / "IMG_0525_22.2.jpg"
OUT = ROOT / "saida" / "video" / "video7" / "capa-07.png"
FONT = ROOT / "editor" / "fonts" / "Poppins-Bold.ttf"
W, H = 1080, 1920
INK, WHITE, LILAC = (23, 19, 31), (255, 255, 255), (185, 167, 243)
LINES = [[("Minha mãe com", WHITE)],
         [("medo de pedir ", WHITE), ("paz", LILAC)],
         [("no ano novo", WHITE)]]

if not FRAME.exists():
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "22.2", "-i", str(SRC), "-frames:v", "1", "-q:v", "2", str(FRAME)], check=True)
im = Image.open(FRAME).convert("RGB").resize((W, H), Image.LANCZOS)
grad = Image.new("L", (1, H))
for y in range(H):
    f = y / H
    a = 0 if f < 0.5 else 0.6 * (f - 0.5) / 0.12 if f < 0.62 else 0.6 + 0.32 * (f - 0.62) / 0.38
    grad.putpixel((0, y), int(255 * min(a, 0.92)))
im = Image.composite(Image.new("RGB", (W, H), INK), im, grad.resize((W, H)))
d = ImageDraw.Draw(im)
font = ImageFont.truetype(str(FONT), 92)
y = 1250
for line in LINES:
    x = 80
    for text, color in line:
        d.text((x, y), text, font=font, fill=color)
        x += d.textlength(text, font=font)
    y += 112
OUT.parent.mkdir(parents=True, exist_ok=True)
im.save(OUT)
im.crop((0, 240, W, 1680)).resize((540, 720)).save("/tmp/claude-0/s/990665564685/scratchpad/capa07-grid.jpg")
print(OUT)
