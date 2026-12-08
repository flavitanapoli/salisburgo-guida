#!/usr/bin/env python3
"""PDF del cruciverba (pagina 1) e soluzioni (pagina 2). Uso: python3 -I gen-cruciverba-pdf.py cw.json FONTDIR out.pdf"""
import json, sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
cw = json.load(open(sys.argv[1], encoding='utf-8')); fd = sys.argv[2]
pdfmetrics.registerFont(TTFont('Atk', fd + '/atk.ttf')); pdfmetrics.registerFont(TTFont('AtkB', fd + '/atkb.ttf')); pdfmetrics.registerFont(TTFont('Cor', fd + '/cor.ttf'))
ORO = (0.69, 0.54, 0.24); NERO = (0.11, 0.1, 0.1)
H, W = cw['H'], cw['W']
cells = {}
for w in cw['words']:
    dr, dc = (0, 1) if w['d'] == 'A' else (1, 0)
    for i, ch in enumerate(w['w']): cells[(w['r'] + dr * i, w['c'] + dc * i)] = ch
starts = sorted({(w['r'], w['c']) for w in cw['words']})
num = {p: i + 1 for i, p in enumerate(starts)}
for w in cw['words']: w['n'] = num[(w['r'], w['c'])]
PW, PH = A4
c = canvas.Canvas(sys.argv[3], pagesize=A4); c.setTitle('Cruciverba di Salisburgo')
def testa(sotto):
    c.setFillColorRGB(*ORO); c.setFont('AtkB', 9); c.drawCentredString(PW / 2, PH - 16 * mm, 'CAMMINO SONORO DI SALISBURGO')
    c.setFillColorRGB(*NERO); c.setFont('Cor', 26); c.drawCentredString(PW / 2, PH - 27 * mm, sotto)
def griglia(x0, ytop, cs, sol):
    for (r, col), ch in cells.items():
        x = x0 + col * cs; y = ytop - (r + 1) * cs
        c.setStrokeColorRGB(*NERO); c.setLineWidth(0.9); c.setFillColorRGB(1, 1, 1); c.rect(x, y, cs, cs, fill=1, stroke=1)
        if (r, col) in num:
            c.setFillColorRGB(*ORO); c.setFont('AtkB', cs * 0.27); c.drawString(x + cs * 0.07, y + cs * 0.7, str(num[(r, col)]))
        if sol or (r, col) in num:
            c.setFillColorRGB(*(NERO if sol else (0.62, 0.62, 0.62))); c.setFont('AtkB', cs * 0.55); c.drawCentredString(x + cs / 2, y + cs * 0.22, ch)
# pagina 1
testa('Il cruciverba della giornata')
c.setFont('Atk', 10.5); c.setFillColorRGB(0.3, 0.3, 0.3)
c.drawCentredString(PW / 2, PH - 34 * mm, 'Tutte le risposte sono nei racconti della guida. La prima lettera di ogni parola c\'è già.')
cs = min(12 * mm, 180 * mm / W); x0 = (PW - W * cs) / 2; ytop = PH - 39 * mm
griglia(x0, ytop, cs, False)
y = ytop - H * cs - 9 * mm
colw = (PW - 30 * mm) / 2
for k, (d, tit) in enumerate([('A', 'Orizzontali'), ('D', 'Verticali')]):
    x = 15 * mm + k * (colw + 6 * mm); yy = y
    c.setFillColorRGB(*ORO); c.setFont('Cor', 15); c.drawString(x, yy, tit); yy -= 5.5 * mm
    for w in sorted([w for w in cw['words'] if w['d'] == d], key=lambda w: w['n']):
        t = '%d. %s (%d)' % (w['n'], w['clue'], len(w['w']))
        c.setFillColorRGB(*NERO); c.setFont('Atk', 11.5)
        words = t.split(); line = ''
        for wd in words:
            if pdfmetrics.stringWidth(line + ' ' + wd, 'Atk', 11.5) > colw - 2 * mm and line:
                c.drawString(x, yy, line); yy -= 5 * mm; line = '   ' + wd
            else: line = (line + ' ' + wd).strip() if not line.startswith('   ') else line + ' ' + wd
        c.drawString(x, yy, line); yy -= 6 * mm
c.showPage()
testa('Soluzioni')
cs = min(10 * mm, 170 * mm / W); x0 = (PW - W * cs) / 2
griglia(x0, PH - 36 * mm, cs, True)
c.save()
