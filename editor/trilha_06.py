"""Trilha original do Reel 06 "2 anos de Zoe" (sintetizada aqui, sem samples): 80 BPM, Fá maior, piano suave + pad.

Calma no começo (a adoção), um pulso leve a partir de "Eu cresci", segura no flash da busca (só pad),
abre na hora do reencontro e fecha quente no "2 anos de casa".
Uso: python editor/trilha_06.py audios/trilha-06.wav [duracao]
"""
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
BEAT = 60 / 80
MARKS = {"pulse": 16.5, "busca": 22.5, "volta": 26.1, "end": 43.6}
CHORDS = [  # 1 por compasso (MIDI): Fmaj7, Am7, Dm7, Bbmaj7
    [41, 57, 60, 64, 69], [45, 57, 60, 64, 67], [38, 57, 60, 65, 69], [46, 58, 62, 65, 69]]


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def piano(f, dur, vel=0.25):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 300))
    s = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .35), (3, .12), (4, .05)))
    return vel * env * s


def pad(f, dur, vel=0.06):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    s = sum(np.sin(2 * np.pi * f * d * t) for d in (1, 1.004, 0.996))
    return vel * env * s / 3


def render(out, total):
    n = int(SR * total)
    mix = np.zeros(n + SR * 4)

    def put(sig, at):
        i = int(at * SR)
        mix[i:i + len(sig)] += sig[:len(mix) - i]

    bar = 4 * BEAT
    b = 0
    while b * bar < total:
        t0 = b * bar
        ch = CHORDS[b % 4]
        busca = MARKS["busca"] <= t0 < MARKS["volta"]
        for m in ch[1:]:
            put(pad(hz(m), bar + 0.4, 0.05 if not busca else 0.07), t0)
        put(pad(hz(ch[0]), bar + 0.4, 0.05), t0)
        if not busca:
            notes = ch[1:] + [ch[2] + 12]
            step = BEAT / 2 if t0 >= MARKS["pulse"] else BEAT
            k, t = 0, t0
            while t < t0 + bar - 1e-6:
                put(piano(hz(notes[k % len(notes)]), 1.6, 0.16 if step < BEAT else 0.2), t)
                k += 1
                t += step
            if t0 >= MARKS["pulse"]:
                put(piano(hz(ch[0]), 2.5, 0.22), t0)
        b += 1
    # sino suave no reencontro
    for k, m in enumerate((77, 81, 84)):
        put(piano(hz(m), 3.0, 0.14), MARKS["volta"] + 0.12 * k)
    mix = mix[:n]
    mix = sosfilt(butter(2, 5000, 'low', fs=SR, output='sos'), mix)
    fade = int(SR * 2.5)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix[:int(SR * .3)] *= np.linspace(0, 1, int(SR * .3))
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 0.5
    st = np.stack([mix, np.roll(mix, int(SR * 0.012))], 1)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    render(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else MARKS["end"])
