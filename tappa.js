/* Salisburgo. Pagina di una tappa (1-5), stile «Partitura»: sfondo chiaro fisso, oro e nero.
   I contenuti stanno in <tappa>/dati.js (window.DOM). Lo stile è qui dentro, così
   il bottone «Scarica la guida» salva anche lui (legge solo i <script src>). */
(function(){
const D=window.DOM,$=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const css=`
:root{color-scheme:light;--bg:#fff;--ink:#1d1b19;--soft:#5e554d;--gold:#b08a3e;--gold2:#d9b45e;--goldtx:#7a5f26;--panel:#faf6ee;--line:#eee3cf;--fs:19px}
*{box-sizing:border-box;min-width:0}
html{font-size:var(--fs)}
body{background:var(--bg);color:var(--ink);font:1rem/1.6 "Atkinson Hyperlegible",system-ui,sans-serif;margin:0;overflow-x:clip;padding-bottom:110px}
body::before{content:"";position:fixed;top:0;left:0;right:0;height:env(safe-area-inset-top,0px);background:var(--ink);z-index:20}
button{font:inherit;color:inherit;cursor:pointer}
h1,h2{font-family:"Cormorant Garamond",Georgia,serif;font-weight:700;line-height:1.02;margin:0}
h1{font-size:clamp(2.2rem,9vw,3.2rem)}h2{font-size:clamp(1.7rem,7vw,2.2rem)}
p{margin:.55em 0}
.w{max-width:620px;margin:0 auto;padding:0 max(16px,env(safe-area-inset-left,0px)) 0 max(16px,env(safe-area-inset-right,0px))}
.bar{position:sticky;top:env(safe-area-inset-top,0px);z-index:10;background:var(--ink);color:#fff;padding:10px 0}
.bar .w{display:flex;align-items:center;gap:12px}.bar .t{flex:1;line-height:1.25}.bar small{display:block;font-size:.75rem;opacity:.8}
.sz{display:flex;gap:6px}.sz a.hm{background:#fff2;border:1px solid #fff6;color:#fff;border-radius:10px;height:44px;padding:0 10px;display:flex;align-items:center;font-weight:700;text-decoration:none;font-size:.85rem}.sz button{background:#fff2;border:1px solid #fff6;color:#fff;border-radius:10px;min-width:48px;height:44px;font-weight:700}
.k{color:var(--gold);font-weight:700;font-size:.85rem}.k a{color:var(--goldtx)}
.scr{padding:18px 0 10px}.scr[hidden]{display:none}
.hd{border-bottom:1px solid var(--line);padding-bottom:6px;margin-bottom:14px}
.sub{color:var(--soft);margin:.4em 0 .2em}
.pill{display:inline-block;background:var(--panel);border-radius:10px;padding:4px 10px;margin:6px 6px 0 0;font-size:.85rem}
.box{background:var(--panel);border-left:4px solid var(--gold);border-radius:0 12px 12px 0;padding:12px 14px;margin:14px 0}
.box b{display:block}
.fig{margin:12px 0}.fig img{display:block;width:100%;max-height:58vh;object-fit:cover;border-radius:14px;background:var(--panel)}
.fig figcaption{font-size:.78rem;color:var(--soft);margin-top:4px}
.ch-h{display:flex;align-items:center;gap:12px;margin:4px 0 6px}.ch-h h2{flex:1}
.ch-h .min{color:var(--soft);font-size:.9rem;white-space:nowrap}
.acts{display:flex;gap:8px;margin:8px 0}
.play,.rd{flex:1;min-height:56px;border-radius:14px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:8px}
.play{background:var(--gold);border:2px solid var(--gold);color:#fff}.play.on{background:var(--ink);border-color:var(--ink)}
.rd{background:#fff;border:2px solid var(--gold);color:var(--goldtx)}
.txt[hidden]{display:none}.txt p.on{background:color-mix(in srgb,var(--gold) 22%,transparent);border-radius:6px}
.soon{font-size:.8rem;color:var(--soft);background:var(--panel);border-radius:10px;padding:6px 10px;display:inline-block;margin:4px 0}
.look label{display:flex;gap:10px;align-items:flex-start;padding:7px 0;min-height:44px}
.look input{width:24px;height:24px;flex:none;accent-color:var(--gold);margin-top:2px}
.next{background:var(--ink);color:#fff;border-radius:18px;padding:16px;margin:20px 0}
.next .k{color:var(--gold2)}.next h2{color:#fff;margin:4px 0 10px}
.next a{display:flex;align-items:center;justify-content:center;min-height:52px;border-radius:12px;font-weight:700;text-decoration:none;margin-top:8px}
.next .a1{background:var(--gold);color:#fff}.next .a2{border:1.5px solid #fff6;color:#fff}
.src{font-size:.85rem;color:var(--soft)}.src a{color:var(--goldtx)}
details summary{min-height:44px;display:flex;align-items:center;font-weight:700;cursor:pointer}
.nav{position:fixed;left:0;right:0;bottom:0;z-index:15;background:#fffffff2;border-top:1px solid var(--line);padding:16px 0 calc(10px + env(safe-area-inset-bottom,0px))}
.nav .w{display:flex;gap:8px;position:relative}
.nav button{min-height:58px;border-radius:14px;font-weight:700;line-height:1.15}
.nav #nb{flex:0 0 34%;background:#fff;border:2px solid var(--line)}
.nav #nf{flex:1;background:var(--gold);border:0;color:#fff}.nav #nf small{display:block;font-size:.72rem;font-weight:600;opacity:.95}
.nav button:disabled{opacity:.35}
.lk{font-family:'Cormorant Garamond',serif;font-size:1.3rem;margin:18px 0 6px}
.apr .acts{margin-top:10px}.quiz{margin:18px 0}.qgo{width:100%;min-height:64px;border:0;border-radius:14px;background:var(--gold);color:#fff;font:700 1.1rem "Atkinson Hyperlegible",system-ui,sans-serif;padding:12px}.qgo small{display:block;font-weight:400;font-size:.85rem;margin-top:3px}
.qq{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;margin-top:10px}.qq h3{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.45rem;margin:.2em 0 .6em;line-height:1.2}.qk{color:var(--goldtx);font-weight:700;font-size:.9rem;margin:0}
.qa{display:block;width:100%;min-height:52px;margin:8px 0;border-radius:12px;border:2px solid var(--gold);background:#fff;color:inherit;font:700 1.05rem "Atkinson Hyperlegible",system-ui,sans-serif;text-align:left;padding:10px 14px}.qa[disabled]{opacity:.55}
.qa.si{background:#2e7d32;border-color:#2e7d32;color:#fff;opacity:1}.qa.si::after{content:" ✓"}.qa.no{background:#b3261e;border-color:#b3261e;color:#fff;opacity:1}.qa.no::after{content:" ✗"}
.qr{font-weight:700;margin:.6em 0}.qr.si{color:#2e7d32}.qr.no{color:#b3261e}.qnx,.qre{width:100%;min-height:52px;border:0;border-radius:12px;background:#1d1b19;color:#fff;font:700 1.05rem "Atkinson Hyperlegible",system-ui,sans-serif;margin-top:6px}
.cc{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:10px 0}.ci{font-weight:700;margin:0 0 6px}.ca{display:block;width:100%;min-height:50px;margin:7px 0;border-radius:12px;border:2px solid var(--gold);background:#fff;color:inherit;font:700 1.02rem "Atkinson Hyperlegible",system-ui,sans-serif;text-align:left;padding:9px 14px}.ca.no{background:#b3261e;border-color:#b3261e;color:#fff}.cl{color:#2e7d32;font-weight:700;margin:4px 0}.cl b{font-size:1.3rem}
.pw{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;margin:18px 0;text-align:center}.pl{display:flex;justify-content:center;gap:6px;margin:8px 0}.pl span{width:40px;height:48px;border:2px solid var(--gold);border-radius:8px;display:flex;align-items:center;justify-content:center;font:700 1.6rem "Cormorant Garamond",Georgia,serif;background:#fff}.pv{border:0;background:none;color:var(--goldtx);font-weight:700;text-decoration:underline;font-size:inherit;padding:4px}
.txt2 p{margin:.6em 0}.txt2 p.on{background:color-mix(in srgb,var(--gold) 22%,transparent);border-radius:6px}
.mus{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:16px 0}.mus b{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:1.3rem}.mus p{font-size:.9rem;margin:.3em 0}.mus .play{width:100%;margin-top:6px}
.pair .fig:nth-child(2) img{aspect-ratio:1201/847;object-fit:cover;object-position:14% 100%}
.ba{position:relative;overflow:hidden;border-radius:14px;touch-action:pan-y;user-select:none;-webkit-user-select:none;background:#222;margin:12px 0 4px}.ba img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;pointer-events:none}.ba .old{position:absolute;inset:0;height:100%;clip-path:inset(0 calc(100% - var(--x,50%)) 0 0)}
.ba .ln{position:absolute;top:0;bottom:0;left:var(--x,50%);width:3px;margin-left:-1.5px;background:#fff;box-shadow:0 0 6px rgba(0,0,0,.6);pointer-events:none}.ba .kn{position:absolute;top:50%;left:var(--x,50%);width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;background:#fff;color:var(--goldtx);display:grid;place-items:center;font-weight:800;font-size:20px;box-shadow:0 2px 8px rgba(0,0,0,.5);pointer-events:none}
.ba .tg{position:absolute;top:10px;padding:4px 10px;border-radius:20px;background:rgba(0,0,0,.6);color:#fff;font-weight:700;font-size:.9rem;pointer-events:none}.ba .tg.l{left:10px}.ba .tg.r{right:10px}.ba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;cursor:ew-resize}
.pnt{background:var(--panel);border-radius:14px;padding:10px;margin:12px 0}.pnt svg{display:block;width:100%;max-width:230px;margin:0 auto}.pnt .pq{font-size:1rem;color:inherit;margin:0 0 .4em}.pnt p{font-size:.85rem;color:var(--soft);text-align:center;margin:.3em 0 0}.pnt a{cursor:pointer}
.nc{position:absolute;top:-28px;left:50%;transform:translateX(-50%);background:#fff;border:1px solid var(--line);border-radius:99px;padding:1px 10px;font-size:.75rem;color:var(--soft)}`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

/* testo grande, condiviso con il Mariendom */
let fs=19;try{fs=+localStorage.getItem('fsD')||19}catch(e){}
const setFs=v=>{fs=Math.max(16,Math.min(26,v));document.documentElement.style.setProperty('--fs',fs+'px');try{localStorage.setItem('fsD',fs)}catch(e){}};
setFs(fs);

const fig=k=>{const p=D.foto&&D.foto[k];return p?`<figure class="fig"><img src="${esc(p.src)}" alt="${esc(p.cap)}" loading="lazy"><figcaption>${esc(p.cap)} Foto: ${esc(p.autore)}, ${esc(p.licenza)}.</figcaption></figure>`:''};
/* caccia al tesoro: un dettaglio facile da vedere per punto, una lettera ciascuno → MOZART */
const CACCIA={mirabell:[['M','Nel giardino cercate un cavallo con le ali.',['un elefante','Pegaso, il cavallo alato','un orso'],1]],
makartplatz:[['O','Sul ponte, guardate i parapetti: cosa ci hanno attaccato le coppie?',['dei lucchetti','dei palloncini','delle scarpe'],0]],
getreidegasse:[['Z','Nella via, alzate gli occhi sopra i negozi: cosa vedete appeso?',['dei salami','delle insegne di ferro','dei cappelli'],1]],
duomo:[['A','In cima alla fontana: chi soffia l\'acqua verso il cielo?',['un tritone','un gatto','un pagliaccio'],0,'Fuori, nella piazza · 1 di 2'],['R','A sinistra dell\'ingresso: dove fu battezzato Mozart?',['in una barca','in una vasca di bronzo sui leoni','in un pozzo'],1,'Dentro il Duomo · 2 di 2']],
stpeter:[['T','Nel cimitero, cosa segna molte tombe?',['delle croci di ferro battuto','delle biciclette','degli ombrelli'],0]]};
const PREMIO={titolo:'Il premio: «Eine kleine Nachtmusik», primo movimento',testo:'Per chi ha trovato tutte le lettere: la melodia scritta sul pentagramma della pagina iniziale.',src:'../audio/mozart-nachtmusik.mp3',cred:'Registrazione: Advent Chamber Orchestra (stagione 2005-06), da Wikimedia Commons, CC BY-SA 2.0.'};
const PAROLA='MOZART';
let tes={};try{tes=JSON.parse(localStorage.getItem('caccia')||'{}')}catch(e){}
const caccia=()=>{const L=CACCIA[D.slug]||[];if(!L.length)return'';return `<h3 class="lk">🔎 Caccia al tesoro</h3><p class="src">Cercate il dettaglio e scegliete la risposta: ogni risposta giusta vale una lettera della parola segreta. Chi trova tutte le lettere avrà un regalo musicale alla fine.</p>${L.map(([l,ind,r,g,et])=>`<div class="cc" data-l="${l}">${et?`<p class="qk">${esc(et)}</p>`:''}<p class="ci">${esc(ind)}</p>${tes[l]?`<p class="cl">✓ ${esc(r[g].charAt(0).toUpperCase()+r[g].slice(1))}. Lettera trovata: <b>${l}</b></p>`:r.map((x,j)=>`<button class="ca" data-j="${j}">${esc(x)}</button>`).join('')}</div>`).join('')}`};
const parola=()=>`<div class="pw"><p class="qk">La parola segreta</p><div class="pl">${[...PAROLA].map(l=>`<span>${tes[l]?l:'·'}</span>`).join('')}</div><p>${[...PAROLA].every(l=>tes[l])?'Avete trovato tutte le lettere: è <b>MOZART</b>!</p>'+mus(PREMIO)+'<p>':`Lettere trovate: ${[...PAROLA].filter(l=>tes[l]).length} su 6. <button class="pv">Mostra la parola</button>`}</p>${[...PAROLA].some(l=>tes[l])?'<p><button class="pv prs">↺ Ricomincia la caccia</button></p>':''}</div>`;
const cacciaClick=e=>{const a=e.target.closest('.ca');if(a){const box=a.closest('.cc'),l=box.dataset.l,it=Object.values(CACCIA).flat().find(x=>x[0]===l);if(+a.dataset.j===it[3]){tes[l]=1;try{localStorage.setItem('caccia',JSON.stringify(tes))}catch(err){}box.innerHTML=`${it[4]?`<p class="qk">${esc(it[4])}</p>`:''}<p class="ci">${esc(it[1])}</p><p class="cl">✓ Giusto! ${esc(it[2][it[3]].charAt(0).toUpperCase()+it[2][it[3]].slice(1))}. Lettera trovata: <b>${l}</b></p>`;document.querySelectorAll('.pw').forEach(w=>w.outerHTML=parola())}else{a.classList.add('no');a.disabled=true;a.textContent='✗ No, riprovate'}return true}
 const rs=e.target.closest('.prs');if(rs){if(!rs.dataset.ok){rs.dataset.ok=1;rs.textContent='Toccate di nuovo per cancellare le lettere trovate';return true}tes={};try{localStorage.removeItem('caccia')}catch(err){}location.reload();return true}
 const v=e.target.closest('.pv');if(v){v.closest('.pw').querySelector('.pl').innerHTML=[...PAROLA].map(l=>`<span>${l}</span>`).join('');const pp=v.parentElement;pp.textContent='La parola segreta è MOZART.';pp.insertAdjacentHTML('afterend',mus(PREMIO));return true}return false};
/* quiz finale (solo nell'ultima tappa): [domanda, risposte, indice della giusta] */
const QUIZ=[
['Chi popola la scala del palazzo di Mirabell?',['santi di legno','angioletti di marmo','leoni di bronzo'],1],
['Il Salzach, che avete attraversato sul ponte, è…',['un fiume','un lago','un canale'],0],
['Per secoli la ricchezza della città, che le ha dato anche il nome, fu…',['l\'argento','il sale','il vino'],1],
['Getreidegasse vuol dire…',['via dei mercanti','via del vino','via del grano'],2],
['Di che colore è la casa dove nacque Mozart?',['rosa','gialla','azzurra'],1],
['Il nome Theophilus, in latino, diventò…',['Augustus','Felix','Amadeus'],2],
['Che cosa del Duomo crollò nel 1944?',['la cupola','la facciata','un campanile'],0],
['Quanti organi ci sono nel Duomo?',['due','sette','dodici'],1],
['A San Pietro si prega da più di milletrecento anni. Chi?',['i cavalieri','le suore','i monaci'],2]];
let qi=0,qok=0;
const quizBox=()=>`<div class="quiz"><button class="qgo">🎵 Cosa vi ricordate di questa visita?<small>9 domande, si risponde con un tocco</small></button><div class="qq" hidden></div></div>`;
const quizQ=el=>{if(qi>=QUIZ.length){el.innerHTML=`<p class="qk">Fine</p><h3>${qok===QUIZ.length?`Perfetto: ${QUIZ.length} risposte giuste su ${QUIZ.length}!`:`Avete risposto giusto a ${qok} domande su ${QUIZ.length}.`}</h3><button class="qre">↺ Ricomincia</button>`;return}
 const [d,r]=QUIZ[qi];el.innerHTML=`<p class="qk">Domanda ${qi+1} di ${QUIZ.length}</p><h3>${esc(d)}</h3>${r.map((x,j)=>`<button class="qa" data-j="${j}">${esc(x)}</button>`).join('')}<p class="qr" hidden></p><button class="qnx" hidden>${qi+1<QUIZ.length?'Avanti →':'Vedi il risultato →'}</button>`};
const quizClick=e=>{const g=e.target.closest('.qgo');if(g){const q=g.nextElementSibling;q.hidden=!q.hidden;if(!q.hidden){qi=0;qok=0;quizQ(q)}return true}
 const a=e.target.closest('.qa');if(a){const el=a.closest('.qq');if(el.querySelector('.qa[disabled]'))return true;const giusta=QUIZ[qi][2],j=+a.dataset.j;
  el.querySelectorAll('.qa').forEach((b,k)=>{b.disabled=true;if(k===giusta)b.classList.add('si');else if(k===j)b.classList.add('no')});
  if(j===giusta)qok++;const r=el.querySelector('.qr');r.hidden=false;r.textContent=j===giusta?'✓ Giusto!':'✗ Non proprio: la risposta giusta è «'+QUIZ[qi][1][giusta]+'».';r.className='qr '+(j===giusta?'si':'no');el.querySelector('.qnx').hidden=false;return true}
 const n=e.target.closest('.qnx');if(n){const el=n.closest('.qq');qi++;quizQ(el);el.closest('.quiz').scrollIntoView({block:'start'});return true}
 const re=e.target.closest('.qre');if(re){qi=0;qok=0;quizQ(re.closest('.qq'));return true}return false};
const mus=m=>`<div class="mus"><b>♪ ${esc(m.titolo)}</b><p>${esc(m.testo)}</p>${m.src?`<button class="play" data-a="${esc(m.src)}">▶ Ascolta la musica</button><p class="src">${esc(m.cred||'')}</p>`:'<p class="soon">Musica facoltativa: in preparazione.</p>'}</div>`;
const prima=b=>b.pair?`<div class="pair"><figure class="fig"><img src="${esc(b.old.src)}" alt="${esc(b.old.cap)}" loading="lazy"><figcaption><b>${esc(b.tagL)}</b> · ${esc(b.old.cap)} Foto: ${esc(b.old.autore)}.</figcaption></figure><figure class="fig"><img src="${esc(b.new.src)}" alt="${esc(b.new.cap)}" loading="lazy"><figcaption><b>${esc(b.tagR)}</b> · ${esc(b.new.cap)} Foto: ${esc(b.new.autore)}, ${esc(b.new.licenza)}.</figcaption></figure><p class="src">${esc(b.nota||'')}</p></div>`:b.old&&b.new?`<div class="ba" style="--x:50%"><img src="${esc(b.new.src)}" alt="${esc(b.new.cap)}"><img class="old" src="${esc(b.old.src)}" alt="${esc(b.old.cap)}"><span class="tg l">${esc(b.tagL)}</span><span class="tg r">${esc(b.tagR)}</span><span class="ln"></span><span class="kn" aria-hidden="true">⇆</span><input type="range" min="0" max="100" value="50" aria-label="Confronto prima e dopo"></div><p class="src">${esc(b.nota||'Trascinate la linea per vedere il prima e il dopo.')}</p>`:'';
/* pianta schematica (non in scala): ingresso in basso, altare in alto; i numeri aprono i capitoli */
const apr=x=>`<div class="mus apr"><b>${esc(x.titolo)}</b>${x.src?`<div class="acts"><button class="play" data-a="${esc(x.src)}">▶ Ascolta</button><button class="rd rd2">📖 Leggi</button></div>`:''}<div class="txt2"${x.src?' hidden':''}>${x.testo.map(p=>`<p>${esc(p)}</p>`).join('')}</div>${x.musica?mus(x.musica):''}</div>`;
const pianta=cur=>{const P=D.pianta,k='#b08a3e',i='#3a2f2b',f='#f3ece6';let s=`<svg viewBox="0 0 200 300" role="img" aria-label="${esc(P.titolo)}">`;
 s+=`<path d="M70 280 V150 H20 V110 H70 V40 Q100 10 130 40 V110 H180 V150 H130 V280 Z" fill="#fff" stroke="${i}" stroke-width="2.5"/>`;
 for(let r=0;r<4;r++){const y=172+r*26;s+=`<rect x="52" y="${y}" width="18" height="22" fill="${f}" stroke="${i}" stroke-width="1.2"/><rect x="130" y="${y}" width="18" height="22" fill="${f}" stroke="${i}" stroke-width="1.2"/>`}
 s+=`<circle cx="100" cy="130" r="22" fill="none" stroke="${k}" stroke-width="2" stroke-dasharray="4 3"/><rect x="90" y="40" width="20" height="10" fill="${i}"/><text x="100" y="64" text-anchor="middle" font-size="10" fill="${i}">altare</text><text x="100" y="296" text-anchor="middle" font-size="10" fill="${i}">ingresso</text>`;
 const qui=P.punti.find(p=>p.cap===cur);
 P.punti.forEach(p=>{const on=p===qui;s+=`<a data-go="${esc(p.cap)}" aria-label="${esc(p.n+'. '+p.nome)}">${on?`<circle cx="${p.x}" cy="${p.y}" r="17" fill="none" stroke="${k}" stroke-width="2"/>`:''}<circle cx="${p.x}" cy="${p.y}" r="12" fill="${on?k:'#fff'}" stroke="${on?'#fff':k}" stroke-width="2"/><text x="${p.x}" y="${p.y+4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="${on?'#fff':k}">${p.n}</text></a>`});
 return `<div class="pnt"><p class="pq">${qui?`Voi siete qui: <b>${qui.n}. ${esc(qui.nome)}</b>`:''}</p>${s}</svg><p>${esc(P.nota)} Toccate un altro numero per andare a quel punto.</p></div>`;};
const C=D.capitoli,N=C.length,haAudio=Object.keys(D.audio||{}).length>0;

/* schermate: 0 = arrivo, 1..N = capitoli, N+1 = fine */
let h=`<div class="bar"><div class="w"><div class="t"><small>Tappa ${D.n} di 5</small><span id="dove">${esc(D.titolo)}</span></div><div class="sz"><a class="hm" href="../" aria-label="Tutte le tappe">☰ Tappe</a><button id="am" aria-label="Testo più piccolo">A−</button><button id="ap" aria-label="Testo più grande">A+</button></div></div></div><main class="w">`;
h+=`<section class="scr" data-s="0"><div class="k"><a href="../">← Tutte le tappe</a> · Tappa ${D.n} di 5</div><h1>${esc(D.titolo)}</h1><p class="sub">${esc(D.sottotitolo)}</p>
 ${fig('copertina')}<span class="pill">${esc(D.durata)}</span><span class="pill">${N} capitoli</span>
 <div class="box"><b>Dove ci ritroviamo</b>${esc(D.ritrovo)}.</div>${D.nota?`<p class="src">${esc(D.nota)}</p>`:''}
 ${caccia()}
 <p><b>🎧 Per ascoltare i racconti servono cuffie o auricolari collegati al telefono.</b></p>${haAudio?'':'<p class="soon">I racconti audio arriveranno presto. Per ora potete leggere.</p>'}</section>`;
C.forEach((c,i)=>{const a=D.audio&&D.audio[c.id];
 h+=`<section class="scr" data-s="${i+1}" id="${c.id}" hidden><div class="k hd">Capitolo ${i+1} di ${N}</div>
 <div class="ch-h"><h2>${esc(c.titolo)}</h2><span class="min">${c.min} min</span></div>
 ${a?`<div class="acts"><button class="play" data-a="${esc(a)}">▶ Ascolta</button><button class="rd">📖 Leggi</button></div>`:''}
 ${c.foto?fig(c.foto):''}<div class="txt"${a?' hidden':''}>${c.testo.map(p=>`<p>${esc(p)}</p>`).join('')}</div>${c.prima?prima(c.prima):''}${c.musica?mus(c.musica):''}${c.apr?apr(c.apr):''}${D.pianta&&D.pianta.punti.some(p=>p.cap===c.id)?pianta(c.id):''}</section>`});
const d=D.dopo;
h+=`<section class="scr" data-s="${N+1}" hidden><div class="k hd">Fine della tappa</div>
 <div class="next">${d.n?`<div class="k">Prossima tappa · ${d.n} di 5</div><h2>${esc(d.nome)}</h2>
 <a class="a1" href="${esc(d.url)}">Apri la tappa ${d.n} →</a>`:`<div class="k">Fine del cammino</div><h2>Avete visto tutte le tappe</h2><a class="a1" href="${esc(d.url)}">Torna all'elenco delle tappe</a>`}
</div>
 ${d.n?'':parola()+quizBox()}
 <details><summary>Fonti e crediti</summary><ul class="src">${D.fonti.map(f=>`<li><a href="${esc(f[1])}">${esc(f[0])}</a></li>`).join('')}</ul>
 ${Object.keys(D.foto||{}).length?`<p class="src"><b>Foto</b>:</p><ul class="src">${Object.values(D.foto).filter((p,i,a)=>a.findIndex(q=>q.link===p.link)===i).map(p=>`<li><a href="${esc(p.link)}">${esc(p.cap.split('.')[0])}</a>: ${esc(p.autore)}, ${p.licUrl?`<a href="${esc(p.licUrl)}">${esc(p.licenza)}</a>`:esc(p.licenza)}</li>`).join('')}</ul>`:''}
 </details></section></main>
<nav class="nav"><div class="w"><span class="nc" id="nc"></span><button id="nb">← Indietro</button><button id="nf"></button></div></nav>`;
document.body.innerHTML=h;
document.querySelectorAll('.ba').forEach(ba=>{const r=ba.querySelector('input');r.oninput=()=>ba.style.setProperty('--x',r.value+'%')});
$('am').onclick=()=>setFs(fs-2);$('ap').onclick=()=>setFs(fs+2);


/* audio con il paragrafo che si illumina */
let snd=null,cur=null;
const stop=()=>{if(snd){snd.pause();snd=null}if(cur){cur.classList.remove('on');cur.textContent=cur.closest('.mus:not(.apr)')?'▶ Ascolta la musica':'▶ Ascolta';cur.closest('.scr').querySelectorAll('.txt p,.txt2 p').forEach(p=>p.classList.remove('on'))}cur=null};
document.addEventListener('click',e=>{if(quizClick(e)||cacciaClick(e))return;const b=e.target.closest('.play');if(b){if(cur===b){stop();return}stop();cur=b;b.classList.add('on');b.textContent='❚❚ Pausa';
  const sc=b.closest('.scr'),ps=b.closest('.mus:not(.apr)')?[]:b.closest('.apr')?[...b.closest('.apr').querySelectorAll('.txt2 p')]:b.closest('.mus')?[]:[...sc.querySelectorAll('.txt p')],len=ps.map(p=>p.textContent.length),tot=len.reduce((x,y)=>x+y,0);
  snd=new Audio(b.dataset.a);snd.ontimeupdate=()=>{if(!snd||!snd.duration)return;const f=snd.currentTime/snd.duration*tot;let s=0,k=0;while(k<len.length-1&&s+len[k]<f){s+=len[k];k++}ps.forEach((p,j)=>p.classList.toggle('on',j===k))};
  snd.onended=stop;snd.onerror=()=>{stop();b.textContent='Audio non disponibile'};snd.play().catch(stop);return}
 const r2=e.target.closest('.rd2');if(r2){const t=r2.closest('.apr').querySelector('.txt2');t.hidden=!t.hidden;r2.textContent=t.hidden?'📖 Leggi':'✕ Chiudi il testo';return}
 const r=e.target.closest('.rd');if(r){const t=r.closest('.scr').querySelector('.txt');t.hidden=!t.hidden;r.textContent=t.hidden?'📖 Leggi':'✕ Chiudi il testo'}});

/* navigazione una schermata alla volta */
const S=[...document.querySelectorAll('.scr')],L=S.length;
const nome=i=>i===0?'Arrivo':i<=N?C[i-1].titolo:'Fine della tappa';
let i=0;try{const m=/^#s(\d+)$/.exec(location.hash);if(m)i=Math.min(L-1,+m[1])}catch(e){}
const show=k=>{stop();i=k;S.forEach((s,j)=>s.hidden=j!==k);$('nb').disabled=k===0;
 $('nf').innerHTML=k===0?`Cominciamo →<small>${esc(C[0].titolo)}</small>`:k<L-1?`Avanti →<small>${esc(nome(k+1))}</small>`:(d.n?`Tappa ${d.n} →<small>${esc(d.nome)}</small>`:'Tutte le tappe →');
 $('nc').textContent=(k+1)+' di '+L;$('dove').textContent=k===0?D.titolo:D.titolo+' · '+nome(k);
 try{history.replaceState(null,'','#s'+k)}catch(e){}window.scrollTo(0,0)};
document.addEventListener('click',e=>{const g=e.target.closest('[data-go]');if(g){const k=C.findIndex(c=>c.id===g.dataset.go);if(k>=0)show(k+1)}});
$('nb').onclick=()=>i>0&&show(i-1);$('nf').onclick=()=>i<L-1?show(i+1):(location.href=d.url);
show(i);
})();
