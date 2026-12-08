import random, json, sys
W=[("SALE","La ricchezza della città, che le ha dato anche il nome"),
("FIUME","Il Salzach, attraversato sul ponte"),
("LUCCHETTI","Quelli delle coppie, sui parapetti del ponte"),
("CAVALLO","Pegaso, nel giardino di Mirabell, è un ___ alato"),
("ANGELI","Popolano la scala del palazzo di Mirabell"),
("GRANO","La Getreidegasse è la via del ___"),
("INSEGNE","Di ferro battuto, sopra le botteghe"),
("GIALLA","Il colore della casa dove nacque Mozart"),
("AMADEUS","Theophilus, in latino"),
("CUPOLA","Quella del Duomo crollò nel 1944"),
("ORGANI","Nel Duomo sono sette"),
("MONACI","A San Pietro pregano da più di milletrecento anni")]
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
    if max(H,Wd)>13: continue
    sc=len(pl)*100-H*Wd*0.3-abs(H*1.3-Wd)*2
    if best is None or sc>best[0]: best=(sc,s,pl,H,Wd,r0,c0)
sc,s,pl,H,Wd,r0,c0=best
print('seed',s,'parole',len(pl),'di',len(W),'griglia',H,'x',Wd)
print('mancano',[w for w,_ in W if w not in [p[0][0] for p in pl]])
json.dump(dict(H=H,W=Wd,words=[dict(w=p[0][0],clue=p[0][1],r=p[1]-r0,c=p[2]-c0,d=p[3]) for p in pl]),open(sys.argv[1],'w'),ensure_ascii=False)
grid=[[' ']*Wd for _ in range(H)]
for p in pl:
    (w,_),r,c,d=p; dr,dc=(0,1) if d=='A' else (1,0)
    for i,ch in enumerate(w): grid[r-r0+dr*i][c-c0+dc*i]=ch
print('\n'.join(''.join(x if x!=' ' else '·' for x in row) for row in grid))
