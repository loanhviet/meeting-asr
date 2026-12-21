"""Chapter 1 figures: waveform/spectrogram/log-Mel of a demo clip and an STNO mask example.

Usage: .venv/bin/python docs/submission/tools/build_theory_figures.py
The log-Mel is computed with NumPy from the formulas in Chapter 1 (25 ms Hann window, 10 ms hop, 80 Mel bands).
"""
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures'
AUDIO = ROOT.parents[1] / 'document/hop_tien_do_du_an_2_phut.wav'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False,
                     'axes.spines.right': False})


def mel(f):
    return 2595 * np.log10(1 + f / 700)


def log_mel(x, fs, n_fft=400, hop=160, bands=80):
    frames = np.lib.stride_tricks.sliding_window_view(x, n_fft)[::hop] * np.hanning(n_fft)
    power = np.abs(np.fft.rfft(frames, n_fft)) ** 2  # |X(m,k)|^2
    edges = 700 * (10 ** (np.linspace(0, mel(fs / 2), bands + 2) / 2595) - 1)
    freqs = np.fft.rfftfreq(n_fft, 1 / fs)
    lo, c, hi = edges[:-2, None], edges[1:-1, None], edges[2:, None]
    fb = np.maximum(0, np.minimum((freqs - lo) / (c - lo), (hi - freqs) / (hi - c)))  # H_b(k)
    return power, np.log(power @ fb.T + 1e-10)


fs, x = wavfile.read(AUDIO)
x = x.astype(float).reshape(len(x), -1)
x = x.mean(axis=1)
if fs != 16000:
    x, fs = resample_poly(x, 16000, fs), 16000
start, dur = 2.0, 6.0
seg = x[int(start * fs):int((start + dur) * fs)]
power, lm = log_mel(seg, fs)
t = np.arange(len(seg)) / fs + start
fig, ax = plt.subplots(3, 1, figsize=(8, 4.6), sharex=True)
ax[0].plot(t, seg, lw=0.4, color='#257de0')
ax[0].set_ylabel('Biên độ')
ax[0].set_title('(a) Dạng sóng x[n], 16 kHz')
ext = [start, start + dur]
ax[1].imshow(10 * np.log10(power.T + 1e-10), origin='lower', aspect='auto', cmap='magma',
             extent=ext + [0, fs / 2000])
ax[1].set_ylabel('Tần số (kHz)')
ax[1].set_title('(b) Phổ công suất STFT (dB), cửa sổ 25 ms, bước 10 ms')
ax[2].imshow(lm.T, origin='lower', aspect='auto', cmap='magma', extent=ext + [0, 80])
ax[2].set_ylabel('Băng Mel')
ax[2].set_xlabel('Thời gian (s)')
ax[2].set_title('(c) Log-Mel spectrogram, 80 băng (như đầu vào của PhoWhisper)')
fig.tight_layout()
fig.savefig(OUT / '1-1-log-mel.png', dpi=200)

# STNO example: A speaks 0-5 s, B speaks 4-7 s; target = A.
tt = np.linspace(0, 8, 801)
a = ((tt >= 0) & (tt < 5)).astype(float)
b = ((tt >= 4) & (tt < 7)).astype(float)
pS = (1 - a) * (1 - b)
pT = a * (1 - b)
pN = 1 - pS - a
pO = a - pT
fig, ax = plt.subplots(6, 1, figsize=(8, 5.2), sharex=True)
rows = [('d(A,t)', a, '#257de0'), ('d(B,t)', b, '#f47230'), ('S', pS, '#999999'),
        ('T', pT, '#2e7d32'), ('N', pN, '#c62828'), ('O', pO, '#6a1b9a')]
for axis, (name, v, color) in zip(ax, rows):
    axis.fill_between(tt, v, step='post', color=color, alpha=0.75)
    axis.set_ylim(0, 1.2)
    axis.set_yticks([])
    axis.set_ylabel(name, rotation=0, ha='right', va='center')
    axis.spines['left'].set_visible(False)
ax[0].set_title('Mặt nạ STNO của người mục tiêu A (A nói 0–5 s, B nói 4–7 s)')
ax[-1].set_xlabel('Thời gian (s)')
fig.tight_layout()
fig.savefig(OUT / '1-2-stno.png', dpi=200)
print('wrote', OUT / '1-1-log-mel.png', OUT / '1-2-stno.png')
