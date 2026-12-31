/* Adrian Wojtasik v8.1 · slider z podglądem, kalkulator, dema, schematy, formularz */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
R.classList.add('js');
/* kalkulator i narzędzia Google mają od 30.12.2026 własne podstrony: stare linki trafiają na miejsce */
if(/strony\.html$/.test(location.pathname)){const h=location.hash;if(/^#(kalkulator|w-cenie|nie-wiem|k-(rodzaj|podstrony|dodatki|opieka))$/.test(h))location.replace('cennik.html'+h);else if(/^#g-/.test(h))location.replace('widocznosc.html'+h)}
requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('ready')));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');

/* pasek górny */
const bar=$('#top-bar'),lts=$$('main .lt'),tm=$('meta[name=theme-color]');let tk=false;
/* położenia sekcji mierzymy tylko po zmianie układu; w trakcie przewijania zostaje samo liczenie */
/* telefon: wysokość bierzemy ze stałej jednostki svh, bo chowanie paska Safari zmienia innerHeight i szarpało treścią */
const flat=matchMedia('(max-width:760px)'),vh=()=>flat.matches?R.clientHeight:innerHeight;
let G=new Map(),VH=vh(),barH=bar.offsetHeight;
const box=e=>{let g=G.get(e);if(!g){const r=e.getBoundingClientRect();g={t:r.top+scrollY,b:r.bottom+scrollY};G.set(e,g)}return g};
const forget=()=>{G=new Map();VH=vh();barH=bar.offsetHeight};
const over=(e,y)=>{const g=box(e);return g.t-scrollY<=y&&g.b-scrollY>=y};
/* Realizacje: tło ściemnia się raz, gdy wjeżdża slider; bez krawędzi między jasną i ciemną częścią */
const scena=$('#scena'),rl={t:()=>box(scena.querySelector('.wheel')).t};
const onS=()=>{bar.classList.toggle('scrolled',scrollY>30);
  if(scena){const noc=rl.t()-scrollY<(flat.matches?barH/2:VH*.62);if(noc!==scena.classList.contains('noc'))scena.classList.toggle('noc',noc)}
  const on=lts.some(s=>over(s,barH/2)&&!(s===scena&&s.classList.contains('noc')));
  if(on!==bar.classList.contains('lt')){bar.classList.toggle('lt',on);if(tm)tm.content=on?'#e9e4da':'#141413'}dockS();tk=false};
/* pasek na telefonie: telefon i wycena pod kciukiem, znika przy kalkulatorze i przy formularzu */
const dock=$('#dock'),kon=$('#kontakt'),cbar=$('#cbar');
const oMnie=$('#o-mnie'),stos=$('.stos');   /* stos kafli ma własny przycisk i potrzebuje całego ekranu, więc pasek na ten czas znika */
/* pasek na dole: „Menu” jest zawsze, „Zadzwoń” i „Wycena” chowają się tam, gdzie ekran ma własny przycisk */
const dockS=()=>{if(!dock||!flat.matches)return;const at=(e,a,b)=>{const g=e&&box(e);return !!g&&g.t-scrollY<a&&g.b-scrollY>b};
  const st=stos&&!stos.classList.contains('luz')&&at(stos,VH*.5,VH*.6),cb=!!cbar&&cbar.classList.contains('on'),k=kon&&box(kon).t-scrollY<VH*.75;
  dock.classList.toggle('on',scrollY>VH*.55&&!k&&!cb&&!st&&!at(oMnie,VH*.7,VH*.3));dock.classList.toggle('kol',cb);
  bar.classList.toggle('cicho',!!stos&&!stos.classList.contains('luz')&&at(stos,barH,barH*2));
  dock.classList.toggle('lt',lts.some(x=>over(x,VH-40)&&!(x===scena&&x.classList.contains('noc'))))};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();

/* menu na telefonie: panel wysuwa się z dołu, a pasek zostaje na wierzchu, więc „Zamknij” jest pod tym samym palcem co „Menu” */
const mb=$('#mbtn'),menu=$('#menu');
if(mb&&menu){menu.hidden=false;menu.inert=true;const sh=menu.firstElementChild,rest=[$('#main'),bar,$('.foot'),cbar].filter(Boolean),lab=mb.querySelector('span');
  const isO=()=>menu.classList.contains('open');
  const set=o=>{sh.style.transform='';menu.classList.toggle('open',o);dock.classList.toggle('open',o);menu.inert=!o;mb.setAttribute('aria-expanded',o);lab.textContent=o?'Zamknij':'Menu';document.body.classList.toggle('locked',o);rest.forEach(x=>x.inert=o)};
  mb.addEventListener('click',()=>set(!isO()));
  menu.addEventListener('click',e=>{if(e.target===menu||e.target.closest('a'))set(false)});
  dock.addEventListener('click',e=>{if(e.target.closest('a')&&isO())set(false)});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&isO()){set(false);mb.focus()}});
  /* przeciągnięcie w dół zamyka; działa tylko w otwartym panelu, strony nie dotyka */
  let y0=null,dy=0;const end=()=>{if(y0===null)return;y0=null;sh.classList.remove('drag');if(dy>70)set(false);else sh.style.transform=''};
  sh.addEventListener('touchstart',e=>{y0=sh.scrollTop<=0&&e.touches.length===1?e.touches[0].clientY:null;dy=0},{passive:true});
  sh.addEventListener('touchmove',e=>{if(y0===null)return;dy=e.touches[0].clientY-y0;if(dy>6){sh.classList.add('drag');sh.style.transform=`translate3d(0,${dy}px,0)`;if(e.cancelable)e.preventDefault()}},{passive:false});
  sh.addEventListener('touchend',end);sh.addEventListener('touchcancel',end);
  matchMedia('(min-width:761px)').addEventListener('change',e=>{if(e.matches)set(false)})}

/* automatyzacje: wybór branży. Klik, strzałki na klawiaturze, „Następna” albo przesunięcie palcem w bok */
$$('.br').forEach(w=>{const tb=[...w.querySelectorAll('[role=tab]')],ps=[...w.querySelectorAll('.br-p')],strip=w.querySelector('.br-t'),nx=w.querySelector('.br-n b'),n=tb.length;let i=0;
  const go=(k,f)=>{i=(k+n)%n;tb.forEach((t,q)=>{t.setAttribute('aria-selected',q===i);t.tabIndex=q===i?0:-1});ps.forEach((p,q)=>{p.classList.toggle('on',q===i);p.inert=q!==i});
    nx.textContent=tb[(i+1)%n].textContent;if(f)tb[i].focus({preventScroll:true});
    strip.scrollTo({left:tb[i].offsetLeft-(strip.clientWidth-tb[i].offsetWidth)/2,behavior:reduce?'instant':'smooth'})};
  /* po zmianie branży z dołu listy wracamy na początek jej przykładów */
  const up=()=>{const y=w.querySelector('.br-ps').getBoundingClientRect().top-strip.offsetHeight-bar.offsetHeight-8;if(y<-4)scrollBy({top:y,behavior:reduce?'instant':'smooth'})};
  tb.forEach((t,k)=>t.addEventListener('click',()=>{go(k);up()}));
  strip.addEventListener('keydown',e=>{const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();go(i+d,true)}else if(e.key==='Home'||e.key==='End'){e.preventDefault();go(e.key==='Home'?0:n-1,true)}});
  w.querySelectorAll('[data-d]').forEach(b=>b.addEventListener('click',()=>{go(i+ +b.dataset.d);up()}));
  let x0=0,yy=0;const pw=w.querySelector('.br-ps');
  pw.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;yy=e.touches[0].clientY},{passive:true});
  pw.addEventListener('touchend',e=>{const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-yy;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*2){go(i+(dx<0?1:-1));up()}},{passive:true});
  const hash=()=>{const k=ps.findIndex(p=>'#'+p.id===location.hash);if(k>=0){go(k);w.scrollIntoView({behavior:'instant'})}return k>=0};
  if(!hash())go(0);addEventListener('hashchange',hash);
  w.querySelectorAll('[data-br]').forEach(a=>a.addEventListener('click',()=>{const m=$('#f-msg');if(m&&(!m.value.trim()||m.value.startsWith('Prowadzę: ')))m.value=a.dataset.br}))});

/* nagrania prawdziwych stron: mniejszy plik na telefonie, przy oszczędzaniu danych zostają zdjęcia */
const small=innerWidth<=760,save=navigator.connection&&navigator.connection.saveData;
const clipSrc=k=>(window.CLIPS&&CLIPS[k])||`img/clip/${k}${small?'-s':''}.mp4`;

/* ekran w hero: film z jednej strony, potem następna; nazwy pod spodem przełączają */
$$('[data-show]').forEach(sh=>{const fr=[...sh.querySelectorAll('.sh')],nm=[...sh.querySelectorAll('.show-n button:not(.show-p)')],btn=sh.querySelector('.show-p'),n=fr.length;
  let i=0,user=reduce||!!save,vis=true,t0=0,raf=0;
  const vid=k=>{let v=fr[k].querySelector('video');if(!v){v=document.createElement('video');v.muted=true;v.playsInline=true;v.setAttribute('playsinline','');v.preload='auto';v.loop=n===1;v.src=clipSrc(fr[k].dataset.k);
      v.addEventListener('playing',()=>v.classList.add('go'));v.addEventListener('ended',()=>go((k+1)%n));fr[k].appendChild(v)}return v};
  const img=k=>{const m=fr[k].querySelector('img');if(m.dataset.src){m.srcset=m.dataset.srcset;m.src=m.dataset.src;delete m.dataset.src;delete m.dataset.srcset}};
  const tick=()=>{raf=0;const v=fr[i].querySelector('video');if(!v||user||!vis)return;const p=v.duration?v.currentTime/v.duration:0;if(nm[i])nm[i].style.setProperty('--p',p.toFixed(3));
    if(p>.4&&n>1){img((i+1)%n);if(p>.55)vid((i+1)%n)}raf=requestAnimationFrame(tick)};
  const sync=()=>{if(user||!vis){fr.forEach(f=>{const v=f.querySelector('video');if(v)v.pause()});return}
    const v=vid(i);const pr=v.play();if(pr)pr.catch(()=>{});if(!raf)raf=requestAnimationFrame(tick)};
  const go=k=>{if(k===i&&n>1)return;const o=fr[i];img(k);if(nm[i]){nm[i].style.removeProperty('--p');nm[i].removeAttribute('aria-current')}
    fr.forEach((f,q)=>{const on=q===k;f.classList.toggle('on',on);f.tabIndex=on?0:-1;if(on)f.removeAttribute('aria-hidden');else f.setAttribute('aria-hidden','true')});
    i=k;if(nm[i])nm[i].setAttribute('aria-current','true');const v=fr[i].querySelector('video');if(v)try{v.currentTime=0}catch(e){}
    setTimeout(()=>{const ov=o.querySelector('video');if(ov&&o!==fr[i]){ov.pause();ov.classList.remove('go')}},950);sync()};
  nm.forEach((b,k)=>b.addEventListener('click',()=>go(k)));
  const label=()=>{btn.setAttribute('aria-pressed',user);btn.setAttribute('aria-label',user?'Włącz film':'Zatrzymaj film')};
  btn.addEventListener('click',()=>{user=!user;label();sync()});label();
  /* film startuje po załadowaniu strony, żeby nie opóźniać pierwszego obrazu */
  const start=()=>new IntersectionObserver(es=>{vis=es[0].isIntersecting;sync()},{threshold:.2}).observe(sh);
  if(document.readyState==='complete')start();else addEventListener('load',start)});

/* slider: przewijanie przesuwa pozycje, środkowa jest aktywna, jej treść stoi obok */
const wheels=$$('.wheel').map(w=>{
  const items=[...w.querySelectorAll('.w-item')],n=items.length,pvs=[...w.querySelectorAll('.pv')];w.style.setProperty('--n',n);
  /* kropki przy tytule: ile jest pozycji w grupie i która jest na ekranie */
  w.querySelectorAll('.w-h,.pv-g').forEach(h=>{const d=document.createElement('span');d.className='dots';d.setAttribute('aria-hidden','true');for(let i=+h.dataset.from;i<=+h.dataset.to;i++){const x=document.createElement('i');x.dataset.i=i;d.appendChild(x)}h.appendChild(d)});
  const hds=[...w.querySelectorAll('.w-h')].map(e=>({e,a:+e.dataset.from,b:+e.dataset.to})),br=(w.dataset.gaps||'').split(',').filter(Boolean).map(Number);
  /* miejsce pozycji na liście; między grupami jest dodatkowy odstęp */
  const pos=items.map((_,i)=>i+br.filter(b=>i>=b).length*.7),grp=items.map((_,i)=>br.filter(b=>i>=b).length);
  const o={w,items,pvs,n,hds,pos,grp,cur:0,to:0,v:0,active:-1};
  items.forEach((it,i)=>{const t=it.querySelector('.w-t');
    t.addEventListener('click',e=>{if(i!==o.active){e.preventDefault();goTo(o,i)}else if(!it.dataset.href)e.preventDefault()});
    t.addEventListener('focus',()=>{if(i!==o.active)goTo(o,i,true)})});
  return o});
const top=el=>box(el).t,len=o=>{const g=box(o.w);return g.b-g.t-VH};
const stepPx=o=>len(o)/Math.max(1,o.n-1);
/* przyklejony kafel zgłasza miejsce, w którym stoi, a nie swoje w układzie: drogę do niego liczymy z wysokości kafli */
const stosY=(g,i)=>{const c=[...g.querySelectorAll('.pv')],h=g.querySelector('.pv-g');let y=g.getBoundingClientRect().top+scrollY+h.offsetHeight;
  for(let k=0;k<=i;k++)y+=parseFloat(getComputedStyle(c[k]).marginTop)+(k<i?c[k].offsetHeight:0);return y-parseFloat(getComputedStyle(c[i]).top)};
function goTo(o,i,instant){if(flat.matches){const p=o.pvs[i],g=p.closest('.w-g'),h=g&&g.querySelector('.pv-g');
  if(g&&g===stos&&!g.classList.contains('luz')){scrollTo({top:Math.max(0,stosY(g,o.pvs.filter(x=>g.contains(x)).indexOf(p))),behavior:instant||reduce?'instant':'smooth'});return}
  scrollTo({top:Math.max(0,p.getBoundingClientRect().top+scrollY-barH-(h?h.offsetHeight:0)+8),behavior:instant||reduce?'instant':'smooth'});return}
  scrollTo({top:top(o.w)+i*stepPx(o),behavior:instant||reduce?'instant':'smooth'})}
const stageH=()=>wheels.length?wheels[0].w.querySelector('.stage').offsetHeight:innerHeight;let SH=stageH();
const gap=()=>innerWidth<=760?SH*.1:Math.min(Math.max(SH*.15,80),150);
const clamp=(v,a,b)=>Math.min(Math.max(v,a),b),soft=t=>t*t*(3-2*t);
/* Ruch: przewijanie wybiera pozycję (o.to), a lista i treść płyną do niej razem jedną krzywą (o.cur).
   Sprężyna jest krytycznie tłumiona: dojeżdża miękko i nigdy nie mija celu, więc nic się nie odbija.
   Przewijanie strony jest zwykłe: bez CSS scroll-snap i bez dociągania po zatrzymaniu, bo to cofało treść. */
const START=.3,SPEED=11,TURN=24;            /* część drogi, po której rusza następna pozycja; tempo; ile px w drugą stronę to zmiana kierunku */
let running=false,last=0,dir=1,ext=scrollY;
function paint(o){if(flat.matches)return;
  const G=gap(),a=clamp(Math.round(o.cur),0,o.n-1),mob=innerWidth<=760,way=mob?44:84,f=clamp(Math.floor(o.cur),0,o.n-1),at=o.pos[f]+((o.pos[f+1]??o.pos[f])-o.pos[f])*(o.cur-f);
  o.items.forEach((it,i)=>{const d=i-o.cur,ad=Math.abs(d);
    const sc=1-Math.min(ad,3)*.17,up=(d<0||mob)&&o.grp[i]!==o.grp[a]?1.2:.6,op=ad>2.4?0:Math.max(0,1-ad*up);
    it.style.transform=`translate3d(0,calc(${((o.pos[i]-at)*G).toFixed(2)}px - 50%),0) scale(${sc.toFixed(4)})`;it.style.opacity=op.toFixed(3);
    it.style.visibility=op<.02?'hidden':'';it.style.transformOrigin='left center'});
  /* treść gaśnie do zera w połowie drogi, dopiero wtedy wchodzi następna: nic się na siebie nie nakłada */
  o.pvs.forEach((p,i)=>{const d=i-o.cur,ad=Math.abs(d),op=reduce?+(i===a):soft(clamp((.5-ad)/.34,0,1)),y=reduce?0:d*way;
    /* sąsiednie panele czekają gotowe (prawie przezroczyste), żeby przeglądarka nie rysowała ich dopiero w ruchu */
    if(ad>1.6){if(p.style.visibility!=='hidden'){p.style.visibility='hidden';p.style.opacity='0'}}
    else{p.style.visibility='visible';p.style.opacity=Math.max(op,.001).toFixed(3);p.style.transform=`translate3d(0,${mob?`${y.toFixed(2)}px`:`calc(-50% + ${y.toFixed(2)}px)`},0) scale(${o.fits[i].toFixed(4)})`}
  });
  o.hds.forEach(h=>{h.e.style.opacity=clamp(1-Math.max(h.a-o.cur,o.cur-h.b,0)*2.2,0,1).toFixed(3);h.e.style.transform=`translate3d(0,${(clamp(h.a-o.cur,0,1)-clamp(o.cur-h.b,0,1))*24}px,0)`});
  if(a!==o.active){o.items.forEach((it,i)=>it.classList.toggle('on',i===a));o.w.querySelectorAll('.dots i').forEach(x=>x.classList.toggle('on',+x.dataset.i===a));o.pvs.forEach((p,i)=>{p.classList.toggle('on',i===a);p.inert=i!==a});o.active=a;o.w.dispatchEvent(new CustomEvent('pozycja',{detail:a}));warm(o);clearTimeout(o.ct);o.ct=setTimeout(()=>clips(o),220)}}
function aim(o){const l=len(o),raw=l>0?clamp((scrollY-top(o.w))/l,0,1)*(o.n-1):0;
  if(raw<=.02)return 0;if(raw>=o.n-1.02)return o.n-1;
  if(dir>0)return raw>o.to+START?Math.floor(raw+1-START):raw<o.to-1?Math.ceil(raw):o.to;
  return raw<o.to-START?Math.ceil(raw-1+START):raw>o.to+1?Math.floor(raw):o.to}
function frame(now){if(flat.matches){running=false;return}
  let again=false;const dt=Math.min(Math.max(now-last,1),40)/1000;last=now;
  wheels.forEach(o=>{
    o.to=aim(o);let x=o.cur-o.to;if(!x&&!o.v&&o.active>=0)return;
    const y=scrollY-top(o.w),off=y<-VH||y>len(o)+VH;
    if(reduce||off){o.cur=o.to;o.v=0}
    else{if(Math.abs(x)>2){x=Math.sign(x);o.v=0}   /* daleki skok (End, link): bez migania wszystkich pozycji po drodze */
      const c=o.v+SPEED*x,e=Math.exp(-SPEED*dt),x1=(x+c*dt)*e;o.v=(o.v-SPEED*c*dt)*e;
      if(x*x1<=0||Math.abs(x1)<.0006&&Math.abs(o.v)<.01){o.cur=o.to;o.v=0}else{o.cur=o.to+x1;again=true}}
    paint(o)});
  if(again)requestAnimationFrame(frame);else running=false}
/* Telefon: zwykła strona. Przewija wyłącznie przeglądarka, treść stoi na miejscu od początku.
   Skrypt tylko zaznacza kropkę bieżącej pozycji i włącza nagranie widocznej realizacji. */
let ios=[];
function mode(){ios.forEach(x=>x.disconnect());ios=[];
  wheels.forEach(o=>{if(flat.matches){
      [...o.items,...o.pvs,...o.hds.map(h=>h.e)].forEach(e=>{e.removeAttribute('style');e.inert=false});
      const set=i=>{if(i===o.active)return;o.active=i;o.w.querySelectorAll('.dots i').forEach(x=>x.classList.toggle('on',+x.dataset.i===i));o.w.dispatchEvent(new CustomEvent('pozycja',{detail:i}));clips(o)};
      o.active=-1;set(0);
      /* w stosie kilka kafli leży na tej samej linii: bieżący to ten na wierzchu, czyli ostatni */
      const na=new Set();const b=new IntersectionObserver(es=>{es.forEach(e=>{const i=o.pvs.indexOf(e.target);if(e.isIntersecting)na.add(i);else na.delete(i)});if(na.size)set(Math.max(...na))},{rootMargin:'-45% 0px -54% 0px'});
      o.pvs.forEach(p=>b.observe(p));ios.push(b)}
    else{o.active=-1;o.v=0;o.fits=o.pvs.map(()=>1);fit(o);o.cur=o.to=aim(o);paint(o)}})}
/* każdy panel ma własną skalę, policzoną z góry: w trakcie przewijania nic nie zmienia rozmiaru */
function fit(o){if(flat.matches)return;const box=o.w.querySelector('.w-pv');if(!box)return;
  const avail=innerWidth<=760?SH-box.offsetTop-88:SH-150;
  o.fits=o.pvs.map(p=>{const h=p.offsetHeight;return h>avail?Math.max(.6,avail/h):1});paint(o)}
/* zdjęcia sąsiednich paneli są dekodowane wcześniej, żeby nie przycinały przy wejściu */
function warm(o){[o.active,o.active+1,o.active-1].forEach(i=>{const p=o.pvs[i];if(p)p.querySelectorAll('img').forEach(m=>{if(!m.dataset.w){m.dataset.w='1';m.loading='eager';if(m.decode)m.decode().catch(()=>{})}})})}
/* realizacje: w kafelku aktywnej pozycji leci nagranie strony */
function clips(o){o.pvs.forEach((p,i)=>{const v=p.querySelector('video[data-clip]');if(!v)return;
  if(i===o.active&&o.seen&&!reduce&&!save){if(!v.src){v.src=clipSrc(v.dataset.clip);v.addEventListener('playing',()=>v.classList.add('go'))}const r=v.play();if(r)r.catch(()=>{})}
  else if(v.src){v.pause();if(i!==o.active){v.classList.remove('go');try{v.currentTime=0}catch(e){}}}})}
wheels.forEach(o=>{if(o.w.querySelector('video[data-clip]'))new IntersectionObserver(es=>{o.seen=es[0].isIntersecting;clips(o)},{rootMargin:'-20% 0px -20% 0px'}).observe(o.w)});
/* stos działa tylko wtedy, gdy każdy kafel mieści się na ekranie (duża czcionka, telefon w poziomie): inaczej zwykła lista */
const stosFit=()=>{if(!stos)return;stos.classList.remove('luz');if(flat.matches)stos.classList.toggle('luz',[...stos.querySelectorAll('.pv')].some(p=>p.offsetHeight+parseFloat(getComputedStyle(p).top)>VH-56))};   /* 56 px na dole zajmuje przycisk „Menu” */
if(stos){stos.addEventListener('focusin',e=>{const p=e.target.closest('.pv'),o=wheels[0],i=o.pvs.indexOf(p);if(flat.matches&&i>=0&&i!==o.active&&e.target.matches(':focus-visible'))goTo(o,i,true)});
  /* zdjęcia stosu pobieramy zaraz po starcie strony, żeby przy szybkim przewijaniu nie było pustych miejsc */
  const zdj=()=>{if(flat.matches)stos.querySelectorAll('img').forEach(m=>{m.loading='eager';if(m.decode)m.decode().catch(()=>{})})};
  if(document.readyState==='complete')zdj();else addEventListener('load',zdj)}
let fitQ=0;const refit=()=>{if(!fitQ)fitQ=requestAnimationFrame(()=>{fitQ=0;VH=vh();stosFit();forget();SH=stageH();wheels.forEach(fit);onS();go1()})};
wheels.forEach(o=>{o.fits=o.pvs.map(()=>1);fit(o);if(window.ResizeObserver){const ro=new ResizeObserver(refit);o.pvs.forEach(p=>ro.observe(p))}});
let rw=innerWidth;addEventListener('resize',()=>{if(flat.matches&&innerWidth===rw)return;rw=innerWidth;refit()});addEventListener('load',refit);if(document.fonts)document.fonts.ready.then(refit);
if(window.ResizeObserver)new ResizeObserver(refit).observe(document.body);
/* linki do pozycji slidera (np. „O mnie” z menu) trafiają na właściwą pozycję */
const toItem=(h,inst)=>{for(const o of wheels){const i=o.items.findIndex(x=>'#'+x.id===h);if(i>=0){goTo(o,i,inst);return true}}return false};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a||a.closest('.w-item')||a.pathname!==location.pathname||!a.hash)return;
  if(toItem(a.hash)){e.preventDefault();history.replaceState(null,'',a.hash)}});
if(location.hash&&wheels.some(o=>o.items.some(x=>'#'+x.id===location.hash))){let mv=false;const go=()=>{if(!mv)toItem(location.hash,true)};
  ['wheel','touchstart','keydown'].forEach(t=>addEventListener(t,()=>mv=true,{once:true,passive:true}));requestAnimationFrame(go);addEventListener('load',()=>{go();setTimeout(go,150);setTimeout(go,500)})}
const kick=()=>{if(flat.matches)return;const y=scrollY;if(dir>0?y>ext:y<ext)ext=y;else if(Math.abs(y-ext)>TURN){dir=-dir;ext=y}go1()};
const go1=()=>{if(!running&&!flat.matches){running=true;last=performance.now();requestAnimationFrame(frame)}};
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);kick();
if(flat.matches)mode();flat.addEventListener('change',()=>{forget();mode();go1()});

/* kalkulator: wszystkie opcje na jednym ekranie, obok karta z rachunkiem; na telefonie karta wysuwa się z dolnego paska */
const calc=$('#calc');
if(calc){
  const pages=$('#c-pages'),po=$('#c-pages-o'),idk=$('#c-idk'),note=$('#c-note'),live=$('#c-live'),cbm=$('#cb-m'),sheet=$('#csh'),X='<svg class="svg-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  const pods=n=>`${n} ${n===1?'podstrona':n%10>1&&n%10<5&&(n<10||n>20)?'podstrony':'podstron'}`;
  const boxes=[...calc.querySelectorAll('input[data-key]')],by=k=>boxes.find(x=>x.dataset.key===k);
  let last=2500,anim,prev=null,mt;
  const say=t=>{live.textContent=t;cbm.textContent=t;clearTimeout(mt);mt=setTimeout(count,2200)};
  const count=()=>{const n=prev.size;cbm.textContent=n>1?`Zobacz ${n} ${n<5?'wybory':'wyborów'}`:'Zobacz, co wybrałeś'};
  const upd=()=>{
    const typ=calc.querySelector('[name=typ]:checked'),op=calc.querySelector('[name=opieka]:checked'),ex=boxes.filter(x=>x.type==='checkbox'&&x.checked),know=!idk.checked,np=know?+pages.value:0,in5='in5' in typ.dataset,care=+op.value;
    po.textContent=know?np:'?';pages.disabled=!know;pages.closest('.stp').classList.toggle('off',!know);
    note.textContent=in5?'5 masz już w cenie, kolejne po 200 zł':'200 zł za każdą';
    /* wiersz: klucz, nazwa, cena, czy można usunąć */
    const rows=[[typ.dataset.key,typ.dataset.l+(in5?' z 5 podstronami':''),+typ.value]];
    if(np)rows.push(['pod','+ '+pods(np),np*200,1]);if(!know)rows.push(['idk','Liczba podstron',0,1]);
    ex.forEach(x=>rows.push([x.dataset.key,x.dataset.l,+x.value,1]));
    const sum=rows.reduce((a,r)=>a+r[2],0),weeks=Math.round(+typ.dataset.w+Math.ceil(np/4)+ex.length*.5);
    if(care)rows.push([op.dataset.key,'Opieka: '+op.dataset.l.toLowerCase(),care,1,1]);
    const now=new Map(rows.map(r=>[r[0],r[1]]));
    $$('[data-bl]').forEach(ul=>{const f=document.activeElement,k=ul.contains(f)&&f.dataset.x;
      ul.innerHTML=rows.map(r=>`<li${prev&&!prev.has(r[0])?' class="nw"':''}><span>${r[1]}</span><b>${r[0]==='idk'?'doradzę':fmt(r[2])+' zł'+(r[4]?' / mies.':'')}</b>${r[3]?`<button type="button" data-x="${r[0]}" aria-label="Usuń: ${r[1]}">${X}</button>`:''}</li>`).join('');
      if(k){const n=ul.querySelector(`[data-x="${k}"]`)||ul.querySelector('button')||ul.parentNode.querySelector('.btn');n.focus({preventScroll:true})}});
    /* mała strona w karcie */
    $$('.mk').forEach(m=>{m.className='mk t-'+typ.dataset.key+ex.map(x=>' h-'+x.dataset.key).join('')+(care?' h-op':'');m.style.setProperty('--sh-n',Math.min(3,Math.ceil(np/3)));
      m.querySelectorAll('.mk-s').forEach((e,i)=>e.classList.toggle('on',i<Math.ceil(np/3)))});
    $$('[data-weeks]').forEach(e=>e.textContent=`Czas: ok. ${weeks} ${weeks%10>1&&weeks%10<5&&(weeks<10||weeks>20)?'tygodnie':'tygodni'}`);
    $$('[data-month]').forEach(e=>e.textContent=care?`+ opieka ${care} zł / mies.`:'');
    if(prev){const add=rows.find(r=>!prev.has(r[0])),del=[...prev].find(([k])=>!now.has(k));
      if(add)say(add[0]==='idk'?'Liczbę podstron doradzę':`${add[3]?'Dodano':'Wybrano'}: ${add[1].replace(/^\+ /,'')}`);else if(del)say('Usunięto: '+del[1].replace(/^\+ /,''));else if(now.get('pod')!==prev.get('pod'))say('Dodatkowo: '+pods(np))}
    prev=now;if(!cbm.textContent.includes(':'))count();
    const outs=$$('[data-sum]');cancelAnimationFrame(anim);const from=last,t0=performance.now();last=sum;
    const step=t=>{const k=clamp((t-t0)/450,0,1),v=fmt(Math.round(from+(sum-from)*(1-Math.pow(1-k,3))));outs.forEach(e=>e.textContent=v);if(k<1)anim=requestAnimationFrame(step)};
    if(reduce)outs.forEach(e=>e.textContent=fmt(sum));else anim=requestAnimationFrame(step);
    calc._summary=`Wycena z kalkulatora: ${rows.filter(r=>!r[4]).map(r=>`${r[1].replace(/^\+ /,'')} (${r[0]==='idk'?'proszę o poradę':fmt(r[2])+' zł'})`).join(', ')}. Razem ok. ${fmt(sum)} zł netto${care?`, opieka ${op.dataset.l.toLowerCase()} ${care} zł/mies.`:''}. Domena i hosting osobno.`};
  calc.addEventListener('input',upd);
  calc.addEventListener('submit',e=>e.preventDefault());
  calc.querySelectorAll('[data-st]').forEach(b=>b.addEventListener('click',()=>{idk.checked=false;pages.value=+pages.value+ +b.dataset.st;upd()}));
  document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-x]');if(!b)return;const k=b.dataset.x;
    if(k==='pod')pages.value=0;else if(k==='idk')idk.checked=false;else if(k.startsWith('op'))by('op0').checked=true;else by(k).checked=false;upd()});
  /* przeglądarka po cofnięciu przywraca wybory: rachunek liczymy z tego, co naprawdę zaznaczone */
  upd();addEventListener('pageshow',()=>{prev=null;upd()});
  $$('[data-send]').forEach(b=>b.addEventListener('click',()=>{if(sheet.open)sheet.close();const m=$('#f-msg');if(m)m.value=calc._summary+'\n\n'+m.value.replace(/^Wycena z kalkulatora:.*\n*/,'')}));
  /* ktoś, kto nie wie, czego potrzebuje: gotowe pytania zamiast pustego pola */
  $('[data-idk]').addEventListener('click',()=>{const m=$('#f-msg');if(m&&(!m.value.trim()||m.value.startsWith('Wycena z kalkulatora:')))m.value='Nie wiem jeszcze, jakiej strony potrzebuję. Proszę o wstępny szkic.\n\nMoja firma zajmuje się: \nKlienci najczęściej pytają o: \nStrona ma mi pomóc w: '});
  $('#cb-o').addEventListener('click',()=>{sheet.showModal();R.classList.add('sh-open')});
  sheet.addEventListener('close',()=>R.classList.remove('sh-open'));
  sheet.addEventListener('click',e=>{if(e.target===sheet||e.target.closest('.csh-x,.bl-in a'))sheet.close()});
  /* pasek tylko tam, gdzie karta nie stoi obok opcji */
  const side=matchMedia('(min-width:981px)');let vis=false;const upc=()=>{cbar.classList.toggle('on',vis&&!side.matches);if(side.matches&&sheet.open)sheet.close();dockS()};
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;upc()},{rootMargin:'-45% 0px -30% 0px'}).observe(calc.querySelector('.bld-o'));side.addEventListener('change',upc);
}

/* dema programów */
$$('[data-demo=rez]').forEach(d=>{const ok=d.querySelector('.dm-ok');let day=d.querySelector('.dm-days .on');
  d.querySelectorAll('.dm-days button').forEach(b=>b.addEventListener('click',()=>{d.querySelectorAll('.dm-days button').forEach(x=>x.classList.toggle('on',x===b));day=b;ok.textContent='Kliknij wolną godzinę.';d.querySelectorAll('.dm-hours button').forEach(x=>x.classList.remove('on'))}));
  d.querySelectorAll('.dm-hours button').forEach(b=>b.addEventListener('click',()=>{d.querySelectorAll('.dm-hours button').forEach(x=>x.classList.toggle('on',x===b));
    ok.innerHTML=`<b>Zarezerwowano: ${day.textContent}, ${b.textContent}.</b><br>Klient dostał potwierdzenie, a dzień wcześniej dostanie SMS.`}))});
$$('[data-demo=wyc]').forEach(d=>{const r=d.querySelector('input[type=range]'),o=d.querySelector('output'),pr=d.querySelector('.dm-price b');
  const u=()=>{const m=+r.value,mat=d.querySelector('[data-k=mat]').checked,gl=d.querySelector('[data-k=gl]').checked;
    o.textContent=m+' m²';pr.textContent=fmt(Math.round(m*(18+(mat?10:0)+(gl?22:0))/10)*10)+' zł'};d.addEventListener('input',u);u()});
$$('[data-demo=pan]').forEach(d=>{const bx=[...d.querySelectorAll('input')],pg=d.querySelector('.dm-prog'),bi=d.querySelector('.dm-bar i');
  const u=()=>{const c=bx.filter(x=>x.checked).length;pg.textContent=`${c} / ${bx.length}`;bi.style.width=(c/bx.length*100)+'%'};d.addEventListener('change',u);u()});
$$('[data-demo=ey]').forEach(d=>{const words=[['el trabajo','praca'],['el gasto','wydatek'],['la factura','faktura'],['el presupuesto','budżet']];let k=0,t;
  const card=d.querySelector('.dm-card');
  const sw=()=>{card.classList.add('sw');setTimeout(()=>{k=(k+1)%words.length;card.querySelector('b').textContent=words[k][0];card.querySelector('.fc-tr').textContent=words[k][1];card.classList.remove('sw')},180)};
  new IntersectionObserver(es=>{if(es[0].isIntersecting){d.classList.add('pop');if(!t)t=setInterval(sw,3200)}else{clearInterval(t);t=0}},{threshold:.4}).observe(d)});

/* schematy automatyzacji: kropka biegnie, węzły się zapalają, na końcu powiadomienie */
$$('[data-flow]').forEach(f=>{f.classList.add('done');f.querySelectorAll('.fn').forEach(n=>n.classList.add('hit'))});   /* schemat od razu w całości, bez animacji */


/* kopiowanie e-maila */
document.addEventListener('click',async e=>{const b=e.target.closest&&e.target.closest('.copy');if(!b)return;
  try{await navigator.clipboard.writeText(b.dataset.copy);const t=b.textContent;b.textContent='Skopiowano';setTimeout(()=>b.textContent=t,1800)}catch(er){}});

/* formularz: gotowa wiadomość otwiera się w WhatsAppie albo w poczcie, tekst można też skopiować */
document.addEventListener('submit',e=>{const f=e.target;if(f.id!=='form')return;e.preventDefault();
  const v=n=>(f.elements[n].value||'').trim(),stt=f.querySelector('.fnote'),cp=f.querySelector('.fcopy');
  const bad=(n,t)=>{f.elements[n].setAttribute('aria-invalid','true');stt.textContent=t;f.elements[n].focus()};
  ['imie','kontakt'].forEach(n=>f.elements[n].removeAttribute('aria-invalid'));
  if(!v('imie'))return bad('imie','Wpisz imię, żebym wiedział, jak się zwracać.');
  const k=v('kontakt');if(!/\S+@\S+\.\S+/.test(k)&&k.replace(/\D/g,'').length<9)return bad('kontakt','Zostaw numer telefonu albo e-mail, żebym mógł odpisać.');
  const body=`Cześć, tu ${v('imie')}.\n\n${v('wiadomosc')||'Chcę zapytać o wycenę.'}\n\nKontakt: ${k}`,wa=!e.submitter||e.submitter.value==='wa';
  if(wa)open('https://wa.me/48791632675?text='+encodeURIComponent(body),'_blank','noopener');
  else location.href=`mailto:eyeamadrian@gmail.com?subject=${encodeURIComponent('Wycena: '+v('imie'))}&body=${encodeURIComponent(body)}`;
  stt.textContent=(wa?'Otwieram WhatsApp':'Otwieram pocztę')+' z gotową wiadomością. Nic się nie otworzyło? Skopiuj ją i wyślij na eyeamadrian@gmail.com.';
  cp.dataset.copy=body;cp.hidden=false});
})();
