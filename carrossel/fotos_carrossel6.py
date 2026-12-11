"""Fotos do carrossel 6 ("Animal não é presente surpresa", 22/12) → carrossel/img/carrossel6/.
Quadros dos vídeos da Zoe em casa (videos/dogos/, baixados da pasta "Family dogos" do Drive). Só recorte.
Uso: python3 carrossel/fotos_carrossel6.py
"""
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
V = RAIZ / 'videos' / 'dogos'
OUT = RAIZ / 'carrossel' / 'img' / 'carrossel6'
OUT.mkdir(parents=True, exist_ok=True)
QUADROS = {
    'capa.jpg': (V / 'v13.mov', 1.0, 'crop=1080:1350:0:470'),           # camiseta do Brasil, trazendo o macaco de pelúcia
    'sala.jpg': (V / 'v13.mov', 1.8, 'crop=1080:1080:0:600'),           # com o brinquedo, perto dos potes
}
for nome, (src, t, vf) in QUADROS.items():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', str(src), '-frames:v', '1', '-vf', vf,
                    '-q:v', '2', str(OUT / nome)], check=True)
    print(nome)

# card 6: foto (não quadro de vídeo), sentada de bandana xadrez olhando pra câmera (Family dogos › DB63F259…JPG)
from PIL import Image, ImageOps
im = ImageOps.exif_transpose(Image.open(V / 'DB63F259-90C2-4967-A8C7-0F76A1F644A6.JPG')).convert('RGB')
im = im.crop((0, 640, 2160, 2160)).resize((1600, 1126), Image.LANCZOS)
im.save(OUT / 'escolha.jpg', quality=90)
print('escolha.jpg', im.size)
