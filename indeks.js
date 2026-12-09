/* Adrian Wojtasik v6 „Indeks” · rozwijane pozycje, podgląd realizacji, formularz */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
R.classList.add('js');requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('ready')));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* pasek górny */
const bar=$('#top-bar');let tk=false;
const onS=()=>{bar.classList.toggle('scrolled',scrollY>30);tk=false};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();

/* indeks: jedna pozycja otwarta naraz */
const rows=$$('.row:not(.lnk)');
function setRow(row,open,scroll){
  const b=row.querySelector('button'),p=row.querySelector('.panel');
  if(open){p.classList.add('shown');clearTimeout(p._t)}
  else p._t=setTimeout(()=>p.classList.remove('shown'),reduce?0:700);
  row.classList.toggle('open',open);b.setAttribute('aria-expanded',String(open));
  if(open&&scroll)setTimeout(()=>row.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'}),reduce?0:380);
}
function openOnly(row,scroll){rows.forEach(r=>{if(r!==row&&r.classList.contains('open'))setRow(r,false)});setRow(row,true,scroll);
  history.replaceState(null,'','#'+row.id)}
rows.forEach(r=>r.querySelector('button').addEventListener('click',()=>{
  if(r.classList.contains('open')){setRow(r,false);history.replaceState(null,'',location.pathname)}else openOnly(r,true)}));
/* linki do pozycji (#kontakt itd.) otwierają ją */
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const r=document.getElementById(a.getAttribute('href').slice(1));
  if(r&&r.classList.contains('row')){e.preventDefault();openOnly(r,true)}}));
const h=location.hash&&document.getElementById(location.hash.slice(1));
if(h&&h.classList.contains('row'))setTimeout(()=>openOnly(h,true),200);

/* klikalne napisy rosną, gdy są na środku ekranu */
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('mid',e.isIntersecting)),{rootMargin:'-46% 0px -46% 0px'});
  $$('.t,.g').forEach(el=>io.observe(el))}

/* podgląd realizacji przy kursorze */
const shot=$('#shot'),si=shot&&shot.querySelector('img');
if(shot&&matchMedia('(hover:hover) and (pointer:fine)').matches){
  let x=0,y=0,cx=0,cy=0,run=false,on=false;
  const loop=()=>{cx+=(x-cx)*.16;cy+=(y-cy)*.16;shot.style.transform=`translate3d(${cx+24}px,${cy-shot.offsetHeight/2}px,0) scale(${on?1:.85})`;
    if(on||Math.abs(x-cx)>.5)requestAnimationFrame(loop);else run=false};
  const go=()=>{if(!run){run=true;requestAnimationFrame(loop)}};
  $$('.works a').forEach(a=>{
    a.addEventListener('mouseenter',e=>{si.src=a.dataset.shot;if(!on){cx=x=e.clientX;cy=y=e.clientY}on=true;shot.classList.add('on');go()});
    a.addEventListener('mousemove',e=>{x=e.clientX;y=e.clientY;go()});
    a.addEventListener('mouseleave',()=>{on=false;shot.classList.remove('on');go()})});
}

/* kopiowanie e-maila */
$$('.copy').forEach(b=>b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(b.dataset.copy);const t=b.textContent;b.textContent='Skopiowano';setTimeout(()=>b.textContent=t,1800)}catch(e){}}));

/* formularz: mailto */
const f=$('#form'),st=$('#form-status');
if(f)f.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(f),imie=(d.get('imie')||'').trim();
  if(!imie){st.textContent='Wpisz imię, żebym wiedział, jak się zwracać.';f.imie.focus();return}
  const body=`Cześć, tu ${imie}.\n\n${(d.get('wiadomosc')||'').trim()}\n\nKontakt: ${(d.get('kontakt')||'').trim()}`;
  location.href=`mailto:eyeamadrian@gmail.com?subject=${encodeURIComponent('Wycena: '+imie)}&body=${encodeURIComponent(body)}`;
  st.textContent='Otwieram pocztę z gotową wiadomością.'});
})();
