import math
CLEF="m12.049 3.5296c0.305 3.1263-2.019 5.6563-4.0772 7.7014-0.9349 0.897-0.155 0.148-0.6437 0.594-0.1022-0.479-0.2986-1.731-0.2802-2.11 0.1304-2.6939 2.3198-6.5875 4.2381-8.0236 0.309 0.5767 0.563 0.6231 0.763 1.8382zm0.651 16.142c-1.232-0.906-2.85-1.144-4.3336-0.885-0.1913-1.255-0.3827-2.51-0.574-3.764 2.3506-2.329 4.9066-5.0322 5.0406-8.5394 0.059-2.232-0.276-4.6714-1.678-6.4836-1.7004 0.12823-2.8995 2.156-3.8019 3.4165-1.4889 2.6705-1.1414 5.9169-0.57 8.7965-0.8094 0.952-1.9296 1.743-2.7274 2.734-2.3561 2.308-4.4085 5.43-4.0046 8.878 0.18332 3.334 2.5894 6.434 5.8702 7.227 1.2457 0.315 2.5639 0.346 3.8241 0.099 0.2199 2.25 1.0266 4.629 0.0925 6.813-0.7007 1.598-2.7875 3.004-4.3325 2.192-0.5994-0.316-0.1137-0.051-0.478-0.252 1.0698-0.257 1.9996-1.036 2.26-1.565 0.8378-1.464-0.3998-3.639-2.1554-3.358-2.262 0.046-3.1904 3.14-1.7356 4.685 1.3468 1.52 3.833 1.312 5.4301 0.318 1.8125-1.18 2.0395-3.544 1.8325-5.562-0.07-0.678-0.403-2.67-0.444-3.387 0.697-0.249 0.209-0.059 1.193-0.449 2.66-1.053 4.357-4.259 3.594-7.122-0.318-1.469-1.044-2.914-2.302-3.792zm0.561 5.757c0.214 1.991-1.053 4.321-3.079 4.96-0.136-0.795-0.172-1.011-0.2626-1.475-0.4822-2.46-0.744-4.987-1.116-7.481 1.6246-0.168 3.4576 0.543 4.0226 2.184 0.244 0.577 0.343 1.197 0.435 1.812zm-5.1486 5.196c-2.5441 0.141-4.9995-1.595-5.6343-4.081-0.749-2.153-0.5283-4.63 0.8207-6.504 1.1151-1.702 2.6065-3.105 4.0286-4.543 0.183 1.127 0.366 2.254 0.549 3.382-2.9906 0.782-5.0046 4.725-3.215 7.451 0.5324 0.764 1.9765 2.223 2.7655 1.634-1.102-0.683-2.0033-1.859-1.8095-3.227-0.0821-1.282 1.3699-2.911 2.6513-3.198 0.4384 2.869 0.9413 6.073 1.3797 8.943-0.5054 0.1-1.0211 0.143-1.536 0.143z"
A,P=2.2,170
w=lambda x:A*math.sin(2*math.pi*x/P)
S=7; L={'F5':12,'D5':19,'B4':26,'G4':33,'E4':40,'D4':43.5}
o=[]
f=lambda v:'%.1f'%v
# righi
o.append('<g class="onde">')
for y in (12,19,26,33,40):
    o.append('<polyline class="r" points="%s"/>'%' '.join(f(x)+','+f(y+w(x)) for x in range(0,341+P,4)))
o.append('</g>')
# chiave (G4 nel ricciolo, y~24.4 nel disegno originale)
k=1.36; cx=26
o.append('<path transform="translate(%s %s) scale(%s)" d="%s"/>'%(f(cx),f(33-24.4*k+w(cx+10)),k,CLEF))
# diesis su F5
def diesis(x,y):
    y+=w(x); return '<path d="M%s %sv13M%s %sv13" class="s" stroke-width="1"/><path d="M%s %sl8 -2.5v2.2l-8 2.5zM%s %sl8 -2.5v2.2l-8 2.5z"/>'%(f(x+1.6),f(y-7),f(x+5),f(y-8),f(x-.8),f(y-1.4),f(x-.8),f(y+3.2))
o.append(diesis(48,12))
# 4/4
for yy in (24.5,38.5):
    o.append('<text x="64" y="%s" class="ts">4</text>'%f(yy+w(64)))
def testa(x,y):
    y+=w(x); return '<ellipse cx="%s" cy="%s" rx="4.1" ry="2.9" transform="rotate(-20 %s %s)"/>'%(f(x),f(y),f(x),f(y))
def gambo(x,y,su=True,lung=21):
    y+=w(x)
    if su: return '<path class="s" d="M%s %sV%s"/>'%(f(x+3.7),f(y-.8),f(y-lung)),(x+3.7,y-lung)
    return '<path class="s" d="M%s %sV%s"/>'%(f(x-3.7),f(y+.8),f(y+lung)),(x-3.7,y+lung)
def nota(x,p,su=True):
    g,top=gambo(x,L[p],su); o.append(testa(x,L[p])+g); return top
def croma(x,p):
    top=nota(x,p); tx,ty=top
    o.append('<path d="M%s %sc0.6 4 6 6 5.2 12.5c-0.2-4.6-3-6.6-5.2-7.4z"/>'%(f(tx-.6),f(ty)))
def pausa8(x):
    y=w(x); o.append('<circle cx="%s" cy="%s" r="1.7"/><path class="s" d="M%s %sc1.6 1.2 3.6 0.6 4.8-1.4L%s %s"/>'%(f(x),f(23+y),f(x),f(23+y),f(x+1.6),f(35+y)))
def pausa4(x):
    y=w(x); o.append('<path transform="matrix(1.3 0 0 1.3 %s %s)" d="M%s %sl4 4.5c-2.5 2-2.6 3.6 0.2 6.6l-0.6 0.4c-2.3-1.6-4.6-0.6-2.6 2.6c-3.6-2.4-2.4-5 1.6-4.4l-4-4.6c2.2-1.8 2.4-3.4-0.6-5.2z" />'%(f(-0.3*x),f(-0.3*(25+y)),f(x-2),f(16+y)))
def barra(x):
    o.append('<path class="s" stroke-width="1.1" d="M%s %sV%s"/>'%(f(x),f(12+w(x)),f(40+w(x))))
# battuta 1: sol(4) pausa(8) re(8) sol(4) pausa(8) re(8)
nota(86,'G4'); pausa8(106); croma(120,'D4'); nota(140,'G4'); pausa8(160); croma(174,'D4'); barra(192)
# battuta 2: sol re sol si (crome legate) re(4) pausa(4)
xs=[(204,'G4'),(222,'D4'),(240,'G4'),(258,'B4')]
b0=(204+3.7, 12.5+w(204+3.7)); b1=(258+3.7, 8+w(258+3.7))
for x,p in xs:
    sx=x+3.7; by=b0[1]+(b1[1]-b0[1])*(sx-b0[0])/(b1[0]-b0[0]); y=L[p]+w(x)
    o.append(testa(x,L[p])+'<path class="s" d="M%s %sV%s"/>'%(f(sx),f(y-.8),f(by)))
o.append('<path d="M%s %sL%s %sV%sL%s %sz"/>'%(f(b0[0]-.5),f(b0[1]),f(b1[0]+.5),f(b1[1]),f(b1[1]+3.2),f(b0[0]-.5),f(b0[1]+3.2)))
nota(280,'D5',su=False); pausa4(300); barra(314)
# 8va
o.append('<text x="80" y="%s" class="va">8<tspan dy="-3" font-size="7">va</tspan></text>'%f(-1+w(80)))
o.append('<path class="s" stroke-width=".9" stroke-dasharray="3 2.5" d="M98 -4H300v5"/>')
svg='''<svg class="staff" viewBox="0 -12 340 70" role="img" aria-label="L'inizio di Eine kleine Nachtmusik di Mozart"><defs><linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="mk"><rect x="0" y="-12" width="340" height="70" fill="url(#fd)"/></mask></defs><g mask="url(#mk)" fill="currentColor"><style>.staff .r{fill:none;stroke:currentColor;stroke-width:.9}.staff .s{fill:none;stroke:currentColor;stroke-width:1.1}.staff .ts{font:700 19px Georgia,serif;text-anchor:middle}.staff .va{font:italic 700 10px Georgia,serif}.staff .onde{animation:onde 9s linear infinite}@keyframes onde{to{transform:translateX(-%dpx)}}@media (prefers-reduced-motion:reduce){.staff .onde{animation:none}}</style>'''%P+''.join(o)+'</g></svg>'
import sys
open(sys.argv[1] if len(sys.argv)>1 else 'staff.svg','w').write(svg)
