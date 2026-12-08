/* Mappa della guida di Salisburgo (8/12/2026, da quella di Linz), usata dalla pagina iniziale e dal Mariendom.
   Con internet: mappa vera (Leaflet + OpenStreetMap) che si ingrandisce con le dita,
   con spilli a capocchia rossa; toccando uno spillo si apre un fumetto con il bottone per la tappa.
   Senza internet: il disegno salvato (mappa-pulita.svg) con gli stessi spilli.
   Dati in mappa-dati.js (creato da strumenti/gen-pulita.py).
   disegnaMappa(contenitore, base) -> base = '' nella pagina iniziale, '../' dentro una tappa. */
(function(){
const LJS='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js',LCSS='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css';
const css=`.mp{position:relative;width:100%;border-radius:14px;overflow:hidden;background:#f6f2ea}
.mp img{display:block;width:100%;height:auto}
.mpv{height:min(70vh,520px);border-radius:14px;overflow:hidden;z-index:0}
.spillo{position:relative;width:30px;height:46px}
.spillo i{position:absolute;left:14px;top:18px;width:2px;height:26px;background:linear-gradient(#777,#bbb);border-radius:1px;transform:rotate(14deg);transform-origin:top}
.spillo b{position:absolute;left:3px;top:0;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8a80,#d01716 45%,#7a0000);box-shadow:0 2px 4px rgba(0,0,0,.45);color:#fff;font:800 12px/24px "Atkinson Hyperlegible",system-ui,sans-serif;text-align:center}
.spillo.pr b{background:radial-gradient(circle at 35% 30%,#9e9e9e,#424242 50%,#111);font-size:11px}
.leaflet-popup-content{margin:12px 14px;font:15px/1.35 "Atkinson Hyperlegible",system-ui,sans-serif}
.leaflet-popup-content b{display:block;font-size:12px;color:#7a5f26;letter-spacing:.06em;text-transform:uppercase}
.leaflet-popup-content .nm{display:block;font:700 19px/1.2 "Cormorant Garamond",Georgia,serif;margin:2px 0 8px}
.leaflet-popup-content a.ap{display:block;text-align:center;background:#b08a3e;color:#fff;border-radius:10px;padding:9px 12px;font-weight:700;text-decoration:none}
.mp0{position:absolute;left:8px;bottom:26px;z-index:500;background:#fff;border:0;border-radius:10px;padding:8px 10px;font:700 13px "Atkinson Hyperlegible",system-ui,sans-serif;box-shadow:0 1px 5px rgba(0,0,0,.3);color:#2b2420}
.pin{position:absolute;transform:translate(-50%,-100%);text-decoration:none}
.pin.fu{transform:none;display:flex;align-items:center;gap:6px;background:rgba(255,255,255,.92);border-radius:10px;padding:6px 9px 6px 6px;font:700 13px/1.2 "Atkinson Hyperlegible",system-ui,sans-serif;color:#2b2420;box-shadow:0 1px 4px rgba(0,0,0,.2)}
.pin.fu .spillo{transform:scale(.8)}
.mp .me{position:absolute;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;background:#1a73e8;border:3px solid #fff;box-shadow:0 0 0 8px rgba(26,115,232,.25)}
.mp .me[hidden]{display:none}
.wc{display:inline-flex;align-items:center;gap:1px;background:#fff;border:2px solid #2b2420;border-radius:8px;padding:1px 4px;font:700 13px/20px "Atkinson Hyperlegible",system-ui,sans-serif;box-shadow:0 1px 3px rgba(0,0,0,.35);white-space:nowrap}.wc.acc{border-color:#1a5fb4}.wc i{font-style:normal;color:#7a5f26;margin-left:2px}
.pin.wcp{transform:translate(-50%,-50%)}`;
const e=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const spillo=(t,cl)=>`<span class="spillo${cl||''}"><i></i><b>${t}</b></span>`;
const stile=()=>{if(!document.getElementById('mpcss')){const s=document.createElement('style');s.id='mpcss';s.textContent=css;document.head.appendChild(s)}};
let stato=null; /* {tipo:'vera', map, me} oppure {tipo:'disegno', el} */

/* senza internet: disegno con gli spilli */
const disegno=(el,base)=>{const M=window.MAPPA,f=M.fuori;
 el.innerHTML=`<div class="mp"><img src="${base+M.img}" alt="Mappa del percorso a piedi">`+
  M.pins.map(p=>`<a class="pin" href="${base+p.url}" style="left:${p.x}%;top:${p.y}%" aria-label="Tappa ${p.n}, ${e(p.nome)}">${spillo(p.n)}</a>`).join('')+
  (f?`<a class="pin fu" href="${base+f.url}" style="left:3%;top:2%">↖${spillo(f.n)}<span>${e(f.nome)}</span></a>`:'')+
  (M.bagni||[]).filter(w=>w.x!=null).map(w=>`<span class="pin wcp" style="left:${w.x}%;top:${w.y}%"><span class="wc${w.acc?' acc':''}">🚻${w.acc?'♿':''}${w.pag?'<i>€</i>':''}</span></span>`).join('')+
  `<span class="me" hidden></span></div>`;
 stato={tipo:'disegno',el}};

/* con internet: Leaflet */
const carica=()=>new Promise((ok,no)=>{if(window.L)return ok();
 const l=document.createElement('link');l.rel='stylesheet';l.href=LCSS;document.head.appendChild(l);
 const s=document.createElement('script');s.src=LJS;s.onload=ok;s.onerror=no;document.head.appendChild(s);setTimeout(no,6000)});
const vera=(el,base)=>{const M=window.MAPPA,L=window.L;
 el.innerHTML='<div class="mpv"></div>';const box=el.firstChild;box.style.position='relative';
 const map=L.map(box,{zoomControl:false,attributionControl:true});L.control.zoom({position:'topright'}).addTo(map);
 L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(map);
 L.polyline(M.via,{color:'#9e1b32',weight:4,dashArray:'2 8',lineCap:'round'}).addTo(map);
 const ico=(t,cl)=>L.divIcon({className:'',html:spillo(t,cl),iconSize:[30,46],iconAnchor:[19,46],popupAnchor:[0,-44]});
 const pop=(n,nome,url)=>`<b>Tappa ${n}</b><span class="nm">${e(nome)}</span><a class="ap" href="${base+url}">Apri la tappa ▶</a>`;
 const tutti=[...M.pins];if(M.fuori)tutti.unshift(M.fuori);
 const mk={};tutti.forEach(p=>{mk[p.n]=L.marker([p.lat,p.lon],{icon:ico(p.n),title:'Tappa '+p.n+', '+p.nome}).addTo(map).bindPopup(pop(p.n,p.nome,p.url))});
 let mp=null;if(M.pranzo)mp=L.marker([M.pranzo.lat,M.pranzo.lon],{icon:ico('🍴',' pr')}).addTo(map).bindPopup(`<span class="nm">${e(M.pranzo.nome)}</span>${e(M.pranzo.via||'')}`);
 (M.bagni||[]).forEach(w=>L.marker([w.lat,w.lon],{icon:L.divIcon({className:'',html:`<span class="wc${w.acc?' acc':''}">🚻${w.acc?'♿':''}${w.pag?'<i>€</i>':''}</span>`,iconSize:[44,28],iconAnchor:[22,14],popupAnchor:[0,-12]}),title:'Bagno: '+w.nome}).addTo(map).bindPopup(`<b>Bagno pubblico</b><span class="nm">${e(w.nome)}</span>${w.acc?'Accessibile in carrozzina. ':'Non accessibile in carrozzina. '}${w.pag?'A pagamento.':'Gratuito.'}`));
 const fit=()=>{map.invalidateSize();map.fitBounds(L.latLngBounds(M.pins.map(p=>[p.lat,p.lon])),{padding:[34,34]})};fit();setTimeout(fit,300);
 if(M.fuori){const b=document.createElement('button');b.className='mp0';b.textContent='↖ 0 · Pöstlingberg';box.appendChild(b);
  L.DomEvent.disableClickPropagation(b);b.onclick=()=>{map.flyTo([M.fuori.lat,M.fuori.lon],15);setTimeout(()=>mk[0].openPopup(),900)}}
 if(mp){const b=document.createElement('button');b.className='mp0';b.textContent='🍴 Pranzo';box.appendChild(b);
  L.DomEvent.disableClickPropagation(b);let su=false;b.onclick=()=>{su=!su;if(su){map.flyTo([M.pranzo.lat,M.pranzo.lon],16);setTimeout(()=>mp.openPopup(),900);b.textContent='↩ Le tappe'}else{map.closePopup();fit();b.textContent='🍴 Pranzo'}}}
 stato={tipo:'vera',map,me:null}};

window.disegnaMappa=function(el,base){
 if(!window.MAPPA||!el)return;stile();
 disegno(el,base);                 /* subito il disegno, poi (se c'è internet) la mappa vera */
 if(navigator.onLine===false)return;
 carica().then(()=>vera(el,base)).catch(()=>{});
};
/* punto blu */
window.dovesono=function(el,cb){
 if(!navigator.geolocation){cb('Questo telefono non dà la posizione.');return}
 cb('Cerco la vostra posizione…');
 navigator.geolocation.getCurrentPosition(p=>{const la=p.coords.latitude,lo=p.coords.longitude;
  if(stato&&stato.tipo==='vera'){const L=window.L;if(stato.me)stato.me.setLatLng([la,lo]);else stato.me=L.circleMarker([la,lo],{radius:9,color:'#fff',weight:3,fillColor:'#1a73e8',fillOpacity:1}).addTo(stato.map);
   stato.map.flyTo([la,lo],Math.max(stato.map.getZoom(),16));cb('Il punto blu siete voi.');return}
  const pj=window.MAPPA.proj,me=el.querySelector('.me'),x=(lo-pj.lon0)/(pj.lon1-pj.lon0),y=(pj.lat1-la)/(pj.lat1-pj.lat0);
  if(x<0||x>1||y<0||y>1){me.hidden=true;cb('Siete fuori dalla mappa: il punto blu comparirà quando sarete nel centro di Salisburgo.');return}
  me.style.left=x*100+'%';me.style.top=y*100+'%';me.hidden=false;cb('Il punto blu siete voi.')},
  ()=>cb('Posizione non disponibile: controllate che la localizzazione del telefono sia accesa.'),{enableHighAccuracy:true,timeout:15000})};
})();
