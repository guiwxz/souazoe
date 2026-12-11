"""Reel 06 "2 anos de Zoe" (16/12, Collab com a Isabela e a @projetosocialventosdosul): ~41 s, 1080x1920, 30 fps, sem narração.

Fotos e vídeos dela em casa (videos/dogos/) com movimento lento + texto na tela na voz da Zoe. Gancho "Eu fui encontrada duas vezes." e fecho
"Há 2 anos eu ganhei uma família. Este ano, uma cidade inteira me devolveu pra ela." Só fatos já contados
(roteiros/2-anos-adocao/plano.md). Busca só de passagem (cartaz, câmeras, reencontro), sem detalhes.
Fotos: carrossel/img/ (+ carrossel2/, carrossel4/) e drive/Zoe archives/IMG_8651.JPG.
Uso: python editor/trilha_06.py audios/trilha-06.wav && python3 editor/build_06.py
  → saida/video/video6/06-2-anos-de-zoe.mp4 (+ -sem-musica.mp4) e legendas-06.ass
"""
import os
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
C = R / 'carrossel' / 'img'
OUT = R / 'saida' / 'video' / 'video6'
TMP = R / 'videos' / 'reel06'
FONTS = R / 'editor' / 'fonts'
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)
FPS = 30

# (imagem, duração s, zoom de→para, foco x,y em 0..1, p&b)
D = R / 'videos' / 'dogos'  # vídeos da Zoe em casa (pasta "Family dogos" do Drive, baixados pelo conector)
SHOTS = [
    (C / 'carrossel2/resgate.jpg', 6.5, (1.00, 1.12), (0.55, 0.35), False),
    (C / 'carrossel2/pelucia.jpg', 3.5, (1.05, 1.15), (0.45, 0.45), False),
    (C / 'carrossel4/capa.jpg', 3.5, (1.12, 1.02), (0.45, 0.40), False),
    (C / 'carrossel2/natal.jpg', 3.0, (1.00, 1.10), (0.40, 0.45), False),
    # "Eu cresci": vídeos dela em casa, tela cheia (CLIP: duração, arquivo, início, zoom de→para)
    ('CLIP', 1.5, D / 'v09.mp4', 12.5, (1.00, 1.06)),   # correndo na grama de peitoral
    ('CLIP', 1.5, D / 'v13.mov', 1.5, (1.00, 1.06)),    # camiseta do Brasil e o brinquedo
    ('CLIP', 1.5, D / 'v10.mov', 3.0, (1.00, 1.06)),    # correndo pela sala
    ('CLIP', 1.5, D / 'v04.mp4', 2.0, (1.00, 1.06)),    # de barriga pra cima no sofá
    ('VIDEO', 3.6, R / 'saida/video/video5/05-os-6-dias-parte-3-sem-musica.mp4', 41.3, (40, 456, 1000, 666)),  # câmera de 18/09: ela atravessando a rua
    (C / '7.jpg', 5.0, (1.00, 1.12), (0.55, 0.40), False),
    ('CLIP', 4.5, D / 'v11.mov', 4.5, (1.00, 1.08)),    # no colo, de bandana xadrez
    ('CLIP', 4.5, D / 'v05.mp4', 15.3, (1.00, 1.08)),   # de moletom verde, segura em casa
]
END = 3.5  # cartela final (ink)

# textos: (início, fim, estilo, texto ASS)
T = []


def at(name):
    return sum(s[1] for s in SHOTS[:name])


def txt(a, b, style, s, y=None):
    pos = rf'{{\pos(540,{y})}}' if y else ''
    T.append((a, b, style, pos + s))


txt(0.3, 3.2, 'Big', r'Eu fui\Nencontrada', 760)
txt(0.9, 3.2, 'BigPink', r'duas vezes.', 1030)
txt(3.4, 6.4, 'Mid', r'A primeira,\Nfilhote, na chuva,\Nnum terreno baldio.', 1000)
txt(at(1) + .2, at(2) - .1, 'Mid', r'Uma ONG\Ncompartilhou.\NA Isabela viu.', 1050)
txt(at(2) + .2, at(3) - .1, 'Mid', r'16/12/2024:\Neles foram\Nme buscar.', 1050)
txt(at(3) + .2, at(4) - .1, 'Mid', r'Primeiro Natal\Nem família.', 1250)
txt(at(4) + .2, at(6) - .1, 'Mid', r'Eu cresci.', 1000)
txt(at(4) + .8, at(6) - .1, 'Hand', r'(um pouco)', 1150)
txt(at(6) + .2, at(8) - .1, 'Mid', r'E tomei conta\Nda casa.', 1000)
txt(at(8) + .2, at(9) - .1, 'Mid', r'Até que, em\Nsetembro, eu sumi\Npor 6 dias.', 1330)
txt(at(9) + .2, at(9) + 2.4, 'Mid', r'Uma cidade\Ninteira me\Nprocurou.', 1000)
txt(at(9) + 2.6, at(10) - .1, 'MidPink', r'E me\Nencontrou\Nde novo.', 1000)
txt(at(10) + .2, at(11) - .1, 'Mid', r'Há 2 anos\Neu ganhei\Numa família.', 1250)
txt(at(11) + .2, at(12) - .1, 'Mid', r'Este ano, uma\Ncidade inteira\Nme devolveu\Npra ela.', 560)
E0 = at(12)
txt(E0 + .1, E0 + END, 'EndBig', r'2 anos\Nde casa.', 800)
txt(E0 + .5, E0 + END, 'EndSub', r'16/12/2024 → 16/12/2026', 1110)
txt(E0 + .9, E0 + END, 'Hand', r'obrigada por tudo.', 1270)
txt(E0 + .5, E0 + END, 'Handle', r'@souazoe.pf', 1420)

ASS = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Big,Poppins ExtraBold,230,&H00E9F1F6,&H00FFFFFF,&H001F1317,&H64000000,0,0,0,0,100,100,-2,0,1,9,0,5,60,60,0,1
Style: BigPink,Poppins ExtraBold,250,&H009948EC,&H00FFFFFF,&H001F1317,&H64000000,0,0,0,0,100,100,-2,0,1,9,0,5,60,60,0,1
Style: Mid,Poppins ExtraBold,150,&H00E9F1F6,&H00FFFFFF,&H001F1317,&H64000000,0,0,0,0,100,100,-1,0,1,8,0,5,70,70,0,1
Style: MidPink,Poppins ExtraBold,170,&H009948EC,&H00FFFFFF,&H001F1317,&H64000000,0,0,0,0,100,100,-1,0,1,8,0,5,70,70,0,1
Style: Hand,Caveat,170,&H00F3A7B9,&H00FFFFFF,&H001F1317,&H64000000,1,0,0,0,100,100,0,-3,1,7,0,5,60,60,0,1
Style: EndBig,Poppins ExtraBold,300,&H00E9F1F6,&H00FFFFFF,&H001F1317,&H00000000,0,0,0,0,100,100,-3,0,1,0,0,5,60,60,0,1
Style: EndSub,Poppins Bold,82,&H00F3A7B9,&H00FFFFFF,&H001F1317,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: Handle,Poppins Bold,80,&H009948EC,&H00FFFFFF,&H001F1317,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h, m = int(t // 3600), int(t % 3600 // 60)
    return f'{h}:{m:02d}:{t % 60:05.2f}'


for a, b, st, s in T:
    ASS += f'Dialogue: 0,{ts(a)},{ts(b)},{st},,0,0,0,,{{\\fad(180,150)}}{s}\n'
(OUT / 'legendas-06.ass').write_text(ASS, encoding='utf-8')


def run(cmd):
    subprocess.run(cmd, check=True)


segs = []
for i, shot in enumerate(SHOTS):
    seg = TMP / f's{i:02d}.mp4'
    if shot[0] == 'VIDEO':  # trecho de vídeo num cartão sobre ink (como na série dos 6 dias)
        _, d, src, ss, (cx, cy, cw, ch) = shot
        n = int(round(d * FPS))
        vf = (f"[0:v]crop={cw}:{ch}:{cx}:{cy},scale=1000:-2,setsar=1[c];"
              f"color=c=0x17131F:s=1080x1920:r={FPS}:d={d}[bg];[bg][c]overlay=40:330,format=yuv420p")
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{d}', '-i', str(src), '-filter_complex', vf,
             '-frames:v', str(n), '-r', str(FPS), '-an', '-c:v', 'libx264', '-crf', '16', str(seg)])
        segs.append(seg)
        continue
    if shot[0] == 'CLIP':  # vídeo em tela cheia (corta para 9:16) com um zoom bem lento
        _, d, src, ss, (z0, z1) = shot
        n = int(round(d * FPS))
        vf = (f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
              f"scale=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=1080x1920:fps={FPS},"
              "eq=saturation=1.05,format=yuv420p")
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss}', '-t', f'{d}', '-i', str(src), '-vf', vf,
             '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', str(seg)])
        segs.append(seg)
        continue
    img, d, (z0, z1), (fx, fy), bw = shot
    n = int(round(d * FPS))
    z = f"'{z0}+({z1}-{z0})*on/{n}'"
    vf = (f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840:(iw-2160)*{fx}:(ih-3840)*{fy},"
          f"zoompan=z={z}:x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d=1:s=1080x1920:fps={FPS}"
          + (",hue=s=0,eq=contrast=1.1:brightness=-0.03" if bw else "")
          + ",format=yuv420p")
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(FPS), '-t', f'{d}', '-i', str(img),
         '-vf', vf, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', str(seg)])
    segs.append(seg)
end = TMP / 'end.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x17131F:s=1080x1920:r={FPS}:d={END}',
     '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', str(end)])
segs.append(end)
lst = TMP / 'list.txt'
lst.write_text(''.join(f"file '{s}'\n" for s in segs))
total = sum(s[1] for s in SHOTS) + END
base = TMP / 'base.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(base)])
ass = str(OUT / 'legendas-06.ass').replace(':', r'\:')
vf = f"ass='{ass}':fontsdir='{FONTS}',fade=t=in:st=0:d=0.3"
sem = OUT / '06-2-anos-de-zoe-sem-musica.mp4'
run(['ffmpeg', '-v', 'error', '-y', '-i', str(base), '-f', 'lavfi', '-t', f'{total}', '-i', 'anullsrc=r=48000:cl=stereo',
     '-vf', vf, '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
     '-shortest', '-movflags', '+faststart', str(sem)])
trilha = R / 'audios' / 'trilha-06.wav'
if trilha.exists():
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(sem), '-i', str(trilha), '-map', '0:v', '-map', '1:a',
         '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest',
         '-movflags', '+faststart', str(OUT / '06-2-anos-de-zoe.mp4')])
print('ok', total)
