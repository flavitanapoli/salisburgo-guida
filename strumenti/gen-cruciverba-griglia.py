import random, json
W=[("PEGASO","Il cavallo alato del giardino di Mirabell"),
("SALOME","La donna per cui Wolf Dietrich costruì il palazzo"),
("MIRABELL","«Bello da vedere»: il nome nuovo del palazzo"),
("DONNER","Scolpì gli angioletti della scala del palazzo"),
("SALZACH","Il fiume del sale"),
("FEINGOLD","Marko, sopravvissuto ai lager: oggi il ponte porta il suo nome"),
("NANNERL","La sorella di Wolfgang"),
("THEOPHILUS","Nome di battesimo di Mozart: in latino diventerà Amadeus"),
("LEOPOLD","Il padre di Mozart, violinista dell'arcivescovo"),
("SOLARI","Santino, l'architetto del Duomo"),
("MASCAGNI","Donato, pittore fiorentino del soffitto del Duomo"),
("VIRGILIO","Il vescovo venuto dall'Irlanda che dedicò la prima cattedrale"),
("RUPERTO","Il vescovo che intorno al 696 fondò San Pietro"),
("MOHR","Joseph, autore delle parole di «Astro del ciel»"),
("CONSTANZE","La moglie di Mozart: cantò nella Messa in do minore"),
("CATACOMBE","Le aperture nella roccia del cimitero di San Pietro"),
("SETTE","Quanti sono gli organi del Duomo"),
("TRITONE","Soffia l'acqua verso il cielo sulla fontana della Residenzplatz"),
("MANZU","Giacomo, scultore della porta della carità"),
("FISCHER","Johann Bernhard ___ von Erlach, architetto del giardino e della Kollegienkirche")]
def build(seed):
    rnd=random.Random(seed); ws=W[:]; rnd.shuffle(ws); ws.sort(key=lambda x:-len(x[0]) if rnd.random()<0.7 else 0)
    g={}; placed=[]
    def can(w,r,c,d):
        dr,dc=(0,1) if d=='A' else (1,0); cross=0
        if (r-dr,c-dc) in g or (r+dr*len(w),c+dc*len(w)) in g: return -1
        for i,ch in enumerate(w):
            p=(r+dr*i,c+dc*i)
            if p in g:
                if g[p][0]!=ch: return -1
                cross+=1
            else:
                for q in [(p[0]+dc,p[1]+dr),(p[0]-dc,p[1]-dr)]:
                    if q in g: return -1
        return cross
    w0=ws[0][0]
    for i,ch in enumerate(w0): g[(0,i)]=(ch,)
    placed.append((ws[0],0,0,'A'))
    for item in ws[1:]:
        w=item[0]; best=None
        for (pr,pc),(ch,) in list(g.items()):
            for i,x in enumerate(w):
                if x!=ch: continue
                for d in 'AD':
                    r,c=(pr,pc-i) if d=='A' else (pr-i,pc)
                    k=can(w,r,c,d)
                    if k>0:
                        rs=[p[0] for p in g]+[r,r+(len(w)-1 if d=='D' else 0)]; cs=[p[1] for p in g]+[c,c+(len(w)-1 if d=='A' else 0)]
                        area=(max(rs)-min(rs)+1)*(max(cs)-min(cs)+1); sq=abs((max(rs)-min(rs))-(max(cs)-min(cs)))
                        sc=k*10-area*0.05-sq*0.5+rnd.random()
                        if best is None or sc>best[0]: best=(sc,r,c,d)
        if best:
            _,r,c,d=best; dr,dc=(0,1) if d=='A' else (1,0)
            for i,ch in enumerate(w): g[(r+dr*i,c+dc*i)]=(ch,)
            placed.append((item,r,c,d))
    rs=[p[0] for p in g]; cs=[p[1] for p in g]
    H=max(rs)-min(rs)+1; Wd=max(cs)-min(cs)+1
    return placed,H,Wd,min(rs),min(cs)
best=None
for s in range(4000):
    pl,H,Wd,r0,c0=build(s)
    if max(H,Wd)>17: continue
    sc=len(pl)*100-H*Wd*0.3-abs(H*1.3-Wd)*2
    if best is None or sc>best[0]: best=(sc,s,pl,H,Wd,r0,c0)
sc,s,pl,H,Wd,r0,c0=best
print('seed',s,'parole',len(pl),'di',len(W),'griglia',H,'x',Wd)
print('mancano',[w for w,_ in W if w not in [p[0][0] for p in pl]])
json.dump(dict(H=H,W=Wd,words=[dict(w=p[0][0],clue=p[0][1],r=p[1]-r0,c=p[2]-c0,d=p[3]) for p in pl]),open('/tmp/cw.json','w'),ensure_ascii=False)
grid=[[' ']*Wd for _ in range(H)]
for p in pl:
    (w,_),r,c,d=p; dr,dc=(0,1) if d=='A' else (1,0)
    for i,ch in enumerate(w): grid[r-r0+dr*i][c-c0+dc*i]=ch
print('\n'.join(''.join(x if x!=' ' else '·' for x in row) for row in grid))
