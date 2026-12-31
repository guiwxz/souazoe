"""Reel 07 "Medo de pedir paz no ano novo" (31/12): trecho de ~7,6 s do videos/IMG_0525.mov (close no rosto da Zoe junto da
Isabela e a câmera se afastando) + headline fixa em caixas creme. Sem narração.
Saída: saida/video/video7/07-medo-de-pedir-paz.mp4 (áudio original) e -sem-audio.mp4 (para pôr um áudio em alta no app).
Vídeo limitado a ~6 Mbit/s (~6 MB) para caber no upload do conector do Drive (~7 MB); o Instagram recomprime de qualquer jeito.
Uso: python3 editor/build_07.py
"""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[1]
SRC = RAIZ / 'videos' / 'IMG_0525.mov'
OUT = RAIZ / 'saida' / 'video' / 'video7'
INI, DUR = 18.8, 7.6
LINHAS = ['Minha mãe com medo de', 'pedir paz no ano novo', 'e eu sumir de novo']
TOPO = 1130  # fica no peito/coleira dela: nada sobre o rosto em nenhum quadro; acima da legenda do Reels

OUT.mkdir(parents=True, exist_ok=True)
font = ImageFont.truetype(str(RAIZ / 'editor' / 'fonts' / 'Poppins-ExtraBold.ttf'), 64)
ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
y = TOPO
for i, t in enumerate(LINHAS):
    x0, y0, x1, y1 = d.textbbox((0, 0), t, font=font)
    w, h = x1 - x0, 64 * 0.74
    px, py = 30, 22
    bx = (1080 - w) / 2 - px
    box = (bx, y, bx + w + 2 * px, y + h + 2 * py)
    d.rectangle((box[0] + 9, box[1] + 9, box[2] + 9, box[3] + 9), fill='#EC4899')  # sombra rosa da identidade
    d.rectangle(box, fill='#F6F1E9')
    d.text(((1080 - w) / 2 - x0, y + py - y0 + (h - (y1 - y0)) / 2 + 2), t, font=font, fill='#17131F')
    y = box[3] + 6
png = OUT / '_headline.png'
ov.save(png)

vf = ('[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v];'
      "[1:v]format=rgba,fade=in:st=0.15:d=0.35:alpha=1[t];[v][t]overlay=0:0:format=auto,format=yuv420p[o]")
base = ['ffmpeg', '-v', 'error', '-y', '-ss', str(INI), '-t', str(DUR), '-i', str(SRC), '-loop', '1', '-t', str(DUR), '-i', str(png),
        '-filter_complex', vf, '-map', '[o]', '-c:v', 'libx264', '-crf', '20', '-maxrate', '6M', '-bufsize', '12M', '-preset', 'slow', '-movflags', '+faststart']
subprocess.run(base + ['-map', '0:a', '-af', 'highpass=f=80,loudnorm=I=-16:TP=-1.5,afade=out:st=%.2f:d=0.4' % (DUR - 0.4),
                       '-c:a', 'aac', '-b:a', '192k', str(OUT / '07-medo-de-pedir-paz.mp4')], check=True)
subprocess.run(base + ['-an', str(OUT / '07-medo-de-pedir-paz-sem-audio.mp4')], check=True)
png.unlink()
print('ok')
