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
    'colo.jpg': (V / 'v12.mov', 20.0, 'crop=720:560:0:90,scale=1080:-2'),  # no colo, de bandana xadrez
    'sala.jpg': (V / 'v13.mov', 1.8, 'crop=1080:1080:0:600'),           # com o brinquedo, perto dos potes
}
for nome, (src, t, vf) in QUADROS.items():
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', str(src), '-frames:v', '1', '-vf', vf,
                    '-q:v', '2', str(OUT / nome)], check=True)
    print(nome)
