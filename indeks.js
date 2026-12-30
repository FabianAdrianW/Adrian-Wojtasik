/* Adrian Wojtasik v8.1 · slider z podglądem, kalkulator, dema, schematy, formularz */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
R.classList.add('js');
/* kalkulator i narzędzia Google mają od 30.12.2026 własne podstrony: stare linki trafiają na miejsce */
if(/strony\.html$/.test(location.pathname)){const h=location.hash;if(/^#(kalkulator|k-(rodzaj|podstrony|dodatki|opieka))$/.test(h))location.replace('cennik.html'+h);else if(/^#g-/.test(h))location.replace('widocznosc.html'+h)}
requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('ready')));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');

/* pasek górny */
const bar=$('#top-bar'),lts=$$('main .lt'),tm=$('meta[name=theme-color]');let tk=false;
/* położenia sekcji mierzymy tylko po zmianie układu; w trakcie przewijania zostaje samo liczenie */
/* telefon: wysokość bierzemy ze stałej jednostki svh, bo chowanie paska Safari zmienia innerHeight i szarpało treścią */
const flat=matchMedia('(max-width:760px)'),vh=()=>{const s=flat.matches&&$('.stage');return s?s.offsetHeight:innerHeight};
let G=new Map(),VH=vh(),barH=bar.offsetHeight;
const box=e=>{let g=G.get(e);if(!g){const r=e.getBoundingClientRect();g={t:r.top+scrollY,b:r.bottom+scrollY};G.set(e,g)}return g};
const forget=()=>{G=new Map();VH=vh();barH=bar.offsetHeight};
const over=(e,y)=>{const g=box(e);return g.t-scrollY<=y&&g.b-scrollY>=y};
/* Realizacje: tło ściemnia się raz, gdy wjeżdża slider; bez krawędzi między jasną i ciemną częścią */
const scena=$('#scena'),rl={t:()=>box(scena.querySelector('.wheel')).t};
const onS=()=>{bar.classList.toggle('scrolled',scrollY>30);
  if(scena){const noc=rl.t()-scrollY<VH*.62;if(noc!==scena.classList.contains('noc'))scena.classList.toggle('noc',noc)}
  const on=lts.some(s=>over(s,barH/2)&&!(s===scena&&s.classList.contains('noc')));
  if(on!==bar.classList.contains('lt')){bar.classList.toggle('lt',on);if(tm)tm.content=on?'#e9e4da':'#141413'}dockS();tk=false};
/* pasek na telefonie: telefon i wycena pod kciukiem, znika przy kalkulatorze i przy formularzu */
const dock=$('#dock'),kon=$('#kontakt'),cbar=$('#cbar');
const oMnie=$('#o-mnie');
const dockS=()=>{if(!dock)return;const k=kon?box(kon).t-scrollY<VH*.75:false,g=oMnie&&box(oMnie),om=g&&g.t-scrollY<VH*.7&&g.b-scrollY>VH*.3;
  dock.classList.toggle('on',scrollY>VH*.55&&!k&&!(cbar&&cbar.classList.contains('on'))&&!om);
  dock.classList.toggle('lt',lts.some(x=>over(x,VH-40)&&!(x===scena&&x.classList.contains('noc'))))};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();

/* menu na telefonie */
const mb=$('#mbtn'),menu=$('#menu');
if(mb&&menu){menu.hidden=false;menu.inert=true;const main=$('#main');
  const set=o=>{menu.classList.toggle('open',o);menu.inert=!o;mb.setAttribute('aria-expanded',o);mb.textContent=o?'Zamknij':'Menu';document.body.classList.toggle('locked',o);if(main)main.inert=o;
    if(o){bar.classList.remove('lt')}else onS()};
  mb.addEventListener('click',()=>set(!menu.classList.contains('open')));
  menu.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open')){set(false);mb.focus()}});
  matchMedia('(min-width:761px)').addEventListener('change',e=>{if(e.matches)set(false)})}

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
  /* przystanek na pierwszej i ostatniej pozycji (tylko telefon, CSS): slider ustawia się równo z ekranem */
  [0,n-1].forEach(i=>{const s=document.createElement('i');s.className='stop';s.style.top=`calc(${i} * var(--step))`;w.appendChild(s)});
  /* kropki przy tytule: ile jest pozycji w grupie i która jest na ekranie */
  w.querySelectorAll('.w-h').forEach(h=>{const d=document.createElement('span');d.className='dots';d.setAttribute('aria-hidden','true');for(let i=+h.dataset.from;i<=+h.dataset.to;i++){const x=document.createElement('i');x.dataset.i=i;d.appendChild(x)}h.appendChild(d)});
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
function goTo(o,i,instant){auto=performance.now()+3000;scrollTo({top:top(o.w)+i*stepPx(o),behavior:instant||reduce?'instant':'smooth'})}
const stageH=()=>wheels.length?wheels[0].w.querySelector('.stage').offsetHeight:innerHeight;let SH=stageH();
const gap=()=>innerWidth<=760?SH*.1:Math.min(Math.max(SH*.15,80),150);
const clamp=(v,a,b)=>Math.min(Math.max(v,a),b),soft=t=>t*t*(3-2*t);
/* Ruch: przewijanie wybiera pozycję (o.to), a lista i treść płyną do niej razem jedną krzywą (o.cur).
   Sprężyna jest krytycznie tłumiona: dojeżdża miękko i nigdy nie mija celu, więc nic się nie odbija.
   Przewijanie strony jest zwykłe: bez CSS scroll-snap i bez dociągania po zatrzymaniu, bo to cofało treść. */
const START=.3,SPEED=11,TURN=24;            /* część drogi, po której rusza następna pozycja; tempo; ile px w drugą stronę to zmiana kierunku */
let running=false,last=0,dir=1,ext=scrollY;
function paint(o){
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
  if(flat.matches)return hold&&hold.o===o?hold.i:Math.abs(raw-o.to)>.55?Math.round(raw):o.to;
  if(raw<=.02)return 0;if(raw>=o.n-1.02)return o.n-1;
  if(dir>0)return raw>o.to+START?Math.floor(raw+1-START):raw<o.to-1?Math.ceil(raw):o.to;
  return raw<o.to-START?Math.ceil(raw-1+START):raw>o.to+1?Math.floor(raw):o.to}
function frame(now){
  let again=false;const dt=Math.min(Math.max(now-last,1),40)/1000;last=now;
  wheels.forEach(o=>{
    o.to=aim(o);let x=o.cur-o.to;if(!x&&!o.v&&o.active>=0)return;
    const y=scrollY-top(o.w),off=y<-VH||y>len(o)+VH;
    if(reduce||off||flat.matches){   /* telefon: ustawiamy tylko cel, a drogę do niego rysuje przeglądarka (CSS transition), płynnie także przy oszczędzaniu baterii */
      o.cur=o.to;o.v=0}
    else{if(Math.abs(x)>2){x=Math.sign(x);o.v=0}   /* daleki skok (End, link): bez migania wszystkich pozycji po drodze */
      const c=o.v+SPEED*x,e=Math.exp(-SPEED*dt),x1=(x+c*dt)*e;o.v=(o.v-SPEED*c*dt)*e;
      if(x*x1<=0||Math.abs(x1)<.0006&&Math.abs(o.v)<.01){o.cur=o.to;o.v=0}else{o.cur=o.to+x1;again=true}}
    paint(o)});
  if(again)requestAnimationFrame(frame);else running=false}
/* Telefon: gdy slider stoi na ekranie, jedno pociągnięcie palcem to dokładnie jedna pozycja, bez względu na siłę.
   Zwykłe przewijanie z rozpędem potrafiło przeskoczyć kilka pozycji naraz. */
let auto=0,sw=null,side=new Map();
const stop=(o,i)=>top(o.w)+i*stepPx(o),jump=y=>{scrollTo({top:y,behavior:'instant'});go1()};
const pinned=()=>wheels.find(o=>{const y=scrollY-top(o.w);return y>-4&&y<len(o)+4});
function swipe(o,d){clearTimeout(holdT);hold=null;const i=o.to+d;
  if(i>=0&&i<o.n)jump(stop(o,i));
  else{auto=performance.now()+3000;const g=box(o.w);scrollTo({top:d>0?g.b:Math.max(0,g.t-VH),behavior:reduce?'instant':'smooth'})}}
let tch=-1e9;document.addEventListener('touchstart',e=>{sw=null;tch=performance.now();auto=0;
  if(!flat.matches||e.touches.length>1||document.body.classList.contains('locked')||document.querySelector('dialog[open]')||e.target.closest('input[type=range],textarea'))return;
  const o=pinned();if(o)sw={o,x:e.touches[0].clientX,y:e.touches[0].clientY,done:false}},{passive:true});
document.addEventListener('touchmove',e=>{if(!sw)return;if(e.touches.length>1){sw=null;return}if(e.cancelable)e.preventDefault();if(sw.done)return;
  const dy=sw.y-e.touches[0].clientY,dx=sw.x-e.touches[0].clientX;if(Math.abs(dy)>28&&Math.abs(dy)>Math.abs(dx)){sw.done=true;swipe(sw.o,Math.sign(dy))}},{passive:false});
['touchend','touchcancel'].forEach(t=>document.addEventListener(t,()=>{sw=null;tch=performance.now()},{passive:true}));
/* rozpęd z sąsiedniej sekcji wygasa na pierwszej (albo ostatniej) pozycji: scena stoi, więc tego nie widać,
   a gdy przewijanie ucichnie, strona po cichu wraca na miejsce tej pozycji */
let hold=null,holdT=0;
function release(){if(!hold)return;const h=hold;jump(stop(h.o,h.i));hold=null}
function guard(){if(!flat.matches)return;
  if(hold){const y=scrollY-top(hold.o.w);if(y<-VH*.5||y>len(hold.o)+4)jump(stop(hold.o,hold.i));clearTimeout(holdT);holdT=setTimeout(release,140);return}
  wheels.forEach(o=>{const y=scrollY-top(o.w),L=len(o),was=side.get(o),now=y<-4?-1:y>L+4?1:0;
    if(was&&now!==was&&performance.now()>auto&&performance.now()-tch<4000){hold={o,i:was<0?0:o.n-1};clearTimeout(holdT);holdT=setTimeout(release,140);side.set(o,0)}else side.set(o,now)})}
/* każdy panel ma własną skalę, policzoną z góry: w trakcie przewijania nic nie zmienia rozmiaru */
function fit(o){const box=o.w.querySelector('.w-pv');if(!box)return;
  const avail=innerWidth<=760?SH-box.offsetTop-88:SH-150;
  o.fits=o.pvs.map(p=>{const h=p.offsetHeight;return h>avail?Math.max(.6,avail/h):1});paint(o)}
/* zdjęcia sąsiednich paneli są dekodowane wcześniej, żeby nie przycinały przy wejściu */
function warm(o){[o.active,o.active+1,o.active-1].forEach(i=>{const p=o.pvs[i];if(p)p.querySelectorAll('img').forEach(m=>{if(!m.dataset.w){m.dataset.w='1';m.loading='eager';if(m.decode)m.decode().catch(()=>{})}})})}
/* realizacje: w kafelku aktywnej pozycji leci nagranie strony */
function clips(o){o.pvs.forEach((p,i)=>{const v=p.querySelector('video[data-clip]');if(!v)return;
  if(i===o.active&&o.seen&&!reduce&&!save){if(!v.src){v.src=clipSrc(v.dataset.clip);v.addEventListener('playing',()=>v.classList.add('go'))}const r=v.play();if(r)r.catch(()=>{})}
  else if(v.src){v.pause();if(i!==o.active){v.classList.remove('go');try{v.currentTime=0}catch(e){}}}})}
wheels.forEach(o=>{if(o.w.querySelector('video[data-clip]'))new IntersectionObserver(es=>{o.seen=es[0].isIntersecting;clips(o)},{rootMargin:'-20% 0px -20% 0px'}).observe(o.w)});
let fitQ=0;const refit=()=>{if(!fitQ)fitQ=requestAnimationFrame(()=>{fitQ=0;forget();SH=stageH();wheels.forEach(fit);onS();go1()})};
wheels.forEach(o=>{o.fits=o.pvs.map(()=>1);fit(o);if(window.ResizeObserver){const ro=new ResizeObserver(refit);o.pvs.forEach(p=>ro.observe(p))}});
let rw=innerWidth;addEventListener('resize',()=>{if(flat.matches&&innerWidth===rw)return;rw=innerWidth;refit()});addEventListener('load',refit);if(document.fonts)document.fonts.ready.then(refit);
if(window.ResizeObserver)new ResizeObserver(refit).observe(document.body);
/* linki do pozycji slidera (np. „O mnie” z menu) trafiają na właściwą pozycję */
const toItem=(h,inst)=>{for(const o of wheels){const i=o.items.findIndex(x=>'#'+x.id===h);if(i>=0){goTo(o,i,inst);return true}}return false};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="#"]');if(a)auto=performance.now()+3000;   /* link przewija przez slider bez zatrzymania */
  if(!a||a.closest('.w-item')||a.pathname!==location.pathname||!a.hash)return;
  if(toItem(a.hash)){e.preventDefault();history.replaceState(null,'',a.hash)}});
if(location.hash&&wheels.some(o=>o.items.some(x=>'#'+x.id===location.hash))){let mv=false;const go=()=>{if(!mv)toItem(location.hash,true)};
  ['wheel','touchstart','keydown'].forEach(t=>addEventListener(t,()=>mv=true,{once:true,passive:true}));requestAnimationFrame(go);addEventListener('load',()=>{go();setTimeout(go,150);setTimeout(go,500)})}
const kick=()=>{guard();const y=scrollY;if(dir>0?y>ext:y<ext)ext=y;else if(Math.abs(y-ext)>TURN){dir=-dir;ext=y}go1()};
const go1=()=>{if(!running){running=true;last=performance.now();requestAnimationFrame(frame)}};
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);kick();

/* kalkulator ceny strony */
const calc=$('#calc');
if(calc){
  const pages=$('#c-pages'),po=$('#c-pages-o'),tot=$('#c-total'),mon=$('#c-month'),list=$('#c-list'),wk=$('#c-weeks'),sends=$$('[data-send]'),sum2=$('#c-sum');let last=0,anim;
  /* jedna linijka objaśnienia pod opcjami: zaznaczona albo wskazana */
  const desc=pv=>{const d=pv.querySelector('.opt-d');if(!d)return null;return d};
  calc.querySelectorAll('.pv').forEach(pv=>{const d=desc(pv);if(!d||d.classList.contains('on'))return;
    const show=l=>{d.textContent=l?l.dataset.d:'';};const cur=()=>{const c=[...pv.querySelectorAll('.opt')].filter(l=>l.querySelector('input').checked);show(c[c.length-1])};
    pv.querySelectorAll('.opt').forEach(l=>{l.addEventListener('mouseenter',()=>show(l));l.addEventListener('mouseleave',cur);l.querySelector('input').addEventListener('change',()=>show(l))});cur()});
  /* pasek z ceną widoczny tylko przy kalkulatorze */
  const cb=$('#cbar');if(cb){const w=calc.querySelector('.wheel'),nc=calc.querySelectorAll('.w-item[id^="k-"]').length;let vis=false,act=0;
    const upc=()=>{cb.classList.toggle('on',vis&&act<nc);dockS()};w.addEventListener('pozycja',e=>{act=e.detail;upc()});
    act=Math.max(0,[...w.querySelectorAll('.w-item')].findIndex(x=>x.classList.contains('on')));
    new IntersectionObserver(es=>{vis=es[0].isIntersecting;upc()},{rootMargin:'-30% 0px -30% 0px'}).observe(calc)}
  const upd=()=>{
    const typ=calc.querySelector('[name=typ]:checked'),op=calc.querySelector('[name=opieka]:checked'),ex=[...calc.querySelectorAll('.chk input:checked')];
    const np=+pages.value;po.textContent=np;
    const rows=[[typ.dataset.l,+typ.value]];if(np)rows.push([`${np} ${np===1?'podstrona':np<5?'podstrony':'podstron'}`,np*400]);
    ex.forEach(x=>rows.push([x.dataset.l,+x.value]));
    const sum=rows.reduce((a,r)=>a+r[1],0),weeks=+typ.dataset.w+Math.ceil(np/4)+ex.reduce((a,x)=>a+ +x.dataset.w,0)*.5;
    if(list)list.innerHTML=rows.map(r=>`<li><span>${r[0]}</span><b>${r[1]?fmt(r[1])+' zł':'wycena'}</b></li>`).join('');
    if(list&&+op.value)list.innerHTML+=`<li><span>Opieka: ${op.dataset.l.toLowerCase()}</span><b>${op.value} zł / mies.</b></li>`;if(sum2)sum2.textContent=fmt(sum);
    mon.textContent=+op.value?`+ opieka ${op.value} zł / mies.`:'';
    const w=Math.round(weeks);wk.textContent=`ok. ${w} ${w<5?'tygodnie':'tygodni'}`;
    cancelAnimationFrame(anim);const from=last,t0=performance.now();last=sum;
    const step=t=>{const k=Math.min(1,(t-t0)/450),e=1-Math.pow(1-k,3);tot.textContent=fmt(Math.round(from+(sum-from)*e));if(k<1)anim=requestAnimationFrame(step)};
    if(reduce)tot.textContent=fmt(sum);else anim=requestAnimationFrame(step);
    calc._summary=`Wycena z kalkulatora: ${rows.map(r=>r[0]+(r[1]?' ('+fmt(r[1])+' zł)':' (do wyceny)')).join(', ')}. Razem ok. ${fmt(sum)} zł netto${+op.value?', '+op.dataset.l.toLowerCase()+' '+op.value+' zł/mies':''}.`};
  calc.addEventListener('input',upd);calc.addEventListener('change',upd);upd();
  sends.forEach(b=>b.addEventListener('click',()=>{const m=$('#f-msg');if(m)m.value=calc._summary+'\n\n'+m.value.replace(/^Wycena z kalkulatora:.*\n*/,'')}));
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
$$('[data-flow]').forEach(f=>{const ns=[...f.querySelectorAll('.fn')];let timers=[];
  const play=()=>{timers.forEach(clearTimeout);timers=[];f.classList.remove('run','done');ns.forEach(n=>n.classList.remove('hit'));void f.offsetWidth;
    if(reduce){ns.forEach(n=>n.classList.add('hit'));f.classList.add('done');return}
    ns[0].classList.add('hit');f.classList.add('run');
    timers.push(setTimeout(()=>ns[1].classList.add('hit'),1100),setTimeout(()=>ns[2].classList.add('hit'),2400),setTimeout(()=>f.classList.add('done'),2700),setTimeout(play,7000))};
  new IntersectionObserver(es=>{if(es[0].isIntersecting)play();else{timers.forEach(clearTimeout);timers=[]}},{threshold:.5}).observe(f)});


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
