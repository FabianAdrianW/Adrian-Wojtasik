/* Adrian Wojtasik v6.2 · pionowy slider pozycji, karta z treścią, podgląd realizacji, formularz */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
R.classList.add('js');requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('ready')));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* pasek górny */
const bar=$('#top-bar');let tk=false;
const onS=()=>{bar.classList.toggle('scrolled',scrollY>30);tk=false};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();

/* karta z treścią */
const sheet=$('#sheet'),sin=$('#sheet-in'),st=$('#sheet-t');let openItem=null,lastFocus=null;
function openSheet(item){
  if(!item||!sheet)return;if(openItem)closeSheet(true);
  const src=item.querySelector('.w-src');if(!src)return;
  openItem=item;lastFocus=document.activeElement;
  st.textContent=item.querySelector('.w-t').textContent;
  src.hidden=false;sin.appendChild(src);sin.scrollTop=0;
  sheet.hidden=false;document.body.classList.add('locked');
  requestAnimationFrame(()=>requestAnimationFrame(()=>sheet.classList.add('open')));
  history.replaceState(null,'','#'+item.id);
  setTimeout(()=>$('.sh-x').focus({preventScroll:true}),reduce?0:400)}
function closeSheet(instant){
  if(!openItem)return;const item=openItem,src=sin.querySelector('.w-src');openItem=null;
  sheet.classList.remove('open');document.body.classList.remove('locked');
  history.replaceState(null,'',location.pathname);
  const done=()=>{if(src){src.hidden=true;item.appendChild(src)}if(!openItem)sheet.hidden=true};
  if(instant||reduce)done();else setTimeout(done,900);
  if(lastFocus&&!instant)lastFocus.focus({preventScroll:true})}
if(sheet){$('.sh-x').addEventListener('click',()=>closeSheet());
  addEventListener('keydown',e=>{if(e.key==='Escape'&&openItem)closeSheet()})}

/* slider: przewijanie przesuwa pozycje, środkowa jest aktywna */
const wheels=$$('.wheel').map(w=>{
  const items=[...w.querySelectorAll('.w-item')],n=items.length;w.style.setProperty('--n',n);
  for(let i=0;i<n;i++){const s=document.createElement('i');s.className='snap';s.style.top=`calc(${i} * var(--step))`;w.appendChild(s)}
  const o={w,items,n,cur:0,active:-1};
  items.forEach((it,i)=>{const t=it.querySelector('.w-t');
    t.addEventListener('click',e=>{if(i!==o.active){e.preventDefault();goTo(o,i)}else if(!it.classList.contains('lnk')){e.preventDefault();openSheet(it)}});
    t.addEventListener('focus',()=>{if(i!==o.active)goTo(o,i,true)})});
  return o});
const stepPx=o=>(o.w.offsetHeight-innerHeight)/Math.max(1,o.n-1);
const top=el=>el.getBoundingClientRect().top+scrollY;
function goTo(o,i,instant){scrollTo({top:top(o.w)+i*stepPx(o),behavior:instant||reduce?'auto':'smooth'})}
const gap=()=>Math.min(Math.max(innerHeight*.16,90),170);
let running=false;
function frame(){
  let again=false;
  wheels.forEach(o=>{
    const len=o.w.offsetHeight-innerHeight,p=len>0?Math.min(Math.max((scrollY-top(o.w))/len,0),1)*(o.n-1):0;
    o.cur+=reduce?(p-o.cur):(p-o.cur)*.14;if(Math.abs(p-o.cur)>.0005)again=true;else o.cur=p;
    const G=gap(),a=Math.round(o.cur);
    o.items.forEach((it,i)=>{const d=i-o.cur,ad=Math.abs(d);
      const sc=1-Math.min(ad,3)*.17,op=ad>3.2?0:Math.max(0,1-ad*.62);
      it.style.transform=`translate3d(0,calc(${(d*G).toFixed(2)}px - 50%),0) scale(${sc.toFixed(4)})`;it.style.opacity=op.toFixed(3);
      it.style.visibility=op<.02?'hidden':'';it.style.transformOrigin='left center'});
    if(a!==o.active){o.items.forEach((it,i)=>it.classList.toggle('on',i===a));o.active=a}});
  if(again)requestAnimationFrame(frame);else running=false}
const kick=()=>{if(!running){running=true;requestAnimationFrame(frame)}};
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);kick();

/* linki #pozycja otwierają kartę */
const byId=id=>{const el=id&&document.getElementById(id);return el&&el.classList.contains('w-item')?el:null};
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const it=byId(a.getAttribute('href').slice(1));if(it){e.preventDefault();openSheet(it)}}));
const h=byId(location.hash.slice(1));if(h)setTimeout(()=>{const o=wheels.find(o=>o.items.includes(h));if(o)goTo(o,o.items.indexOf(h),true);openSheet(h)},150);

/* podgląd realizacji przy kursorze */
const shot=$('#shot'),si=shot&&shot.querySelector('img');
if(shot&&matchMedia('(hover:hover) and (pointer:fine)').matches){
  let x=0,y=0,cx=0,cy=0,run=false,on=false;
  const loop=()=>{cx+=(x-cx)*.16;cy+=(y-cy)*.16;shot.style.transform=`translate3d(${cx+28}px,${cy-shot.offsetHeight/2}px,0)`;
    if(on||Math.abs(x-cx)>.5)requestAnimationFrame(loop);else run=false};
  const go=()=>{if(!run){run=true;requestAnimationFrame(loop)}};
  document.addEventListener('mouseover',e=>{const a=e.target.closest&&e.target.closest('.works a');if(!a)return;
    si.src=a.dataset.shot;if(!on){cx=x=e.clientX;cy=y=e.clientY}on=true;shot.classList.add('on');go()});
  document.addEventListener('mousemove',e=>{x=e.clientX;y=e.clientY;if(on)go()});
  document.addEventListener('mouseout',e=>{const a=e.target.closest&&e.target.closest('.works a');if(a&&!a.contains(e.relatedTarget)){on=false;shot.classList.remove('on');go()}});
}

/* kopiowanie e-maila */
document.addEventListener('click',async e=>{const b=e.target.closest&&e.target.closest('.copy');if(!b)return;
  try{await navigator.clipboard.writeText(b.dataset.copy);const t=b.textContent;b.textContent='Skopiowano';setTimeout(()=>b.textContent=t,1800)}catch(er){}});

/* formularz: mailto */
document.addEventListener('submit',e=>{const f=e.target;if(f.id!=='form')return;e.preventDefault();
  const d=new FormData(f),imie=(d.get('imie')||'').trim(),stt=f.querySelector('.fnote');
  if(!imie){stt.textContent='Wpisz imię, żebym wiedział, jak się zwracać.';f.imie.focus();return}
  const body=`Cześć, tu ${imie}.\n\n${(d.get('wiadomosc')||'').trim()}\n\nKontakt: ${(d.get('kontakt')||'').trim()}`;
  location.href=`mailto:eyeamadrian@gmail.com?subject=${encodeURIComponent('Wycena: '+imie)}&body=${encodeURIComponent(body)}`;
  stt.textContent='Otwieram pocztę z gotową wiadomością.'});
})();
