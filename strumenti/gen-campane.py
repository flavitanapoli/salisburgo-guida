#!/usr/bin/env python3
"""Crea una versione a campane della melodia di «Stille Nacht» (F. X. Gruber, 1818, pubblico dominio).
Suono sintetizzato qui, nessuna registrazione esterna. Uso: python3 -I strumenti/gen-campane.py USCITA.wav"""
import sys, wave, numpy as np
SR = 44100
N = {'C4':60,'D4':62,'E4':64,'F4':65,'G4':67,'A4':69,'B4':71,'C5':72,'D5':74,'E5':76,'F5':77}
# (nota, durata in crome) — tempo 6/8
MEL = [('G4',3),('A4',1),('G4',2),('E4',6), ('G4',3),('A4',1),('G4',2),('E4',6),
       ('D5',4),('D5',2),('B4',6), ('C5',4),('C5',2),('G4',6),
       ('A4',4),('A4',2),('C5',3),('B4',1),('A4',2), ('G4',3),('A4',1),('G4',2),('E4',6),
       ('A4',4),('A4',2),('C5',3),('B4',1),('A4',2), ('G4',3),('A4',1),('G4',2),('E4',6),
       ('D5',4),('D5',2),('F5',3),('D5',1),('B4',2), ('C5',6),('E5',6),
       ('C5',3),('G4',1),('E4',2),('G4',3),('F4',1),('D4',2), ('C4',12)]
CROMA = 0.3
def campana(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.zeros_like(t)
    for r, a, d in [(1, 1.0, 1.6), (2.0, 0.35, 1.0), (2.76, 0.25, 0.7), (5.4, 0.12, 0.35), (8.93, 0.05, 0.2)]:
        s += a * np.exp(-t / d) * np.sin(2 * np.pi * f * r * t)
    att = np.minimum(1, t / 0.004)
    return s * att
tot = sum(d for _, d in MEL) * CROMA + 4
out = np.zeros(int(SR * tot))
pos = 0.5
for n, d in MEL:
    f = 440 * 2 ** ((N[n] - 69) / 12)
    x = campana(f, 3.5); i = int(pos * SR)
    out[i:i + len(x)] += x[:len(out) - i]
    pos += d * CROMA
# basso leggero sul primo tempo di ogni battuta (do e sol)
out /= np.max(np.abs(out)) * 1.1
pcm = (out * 32767).astype('<i2')
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('durata', round(tot, 1), 's')
