/* Adrian Wojtasik v6.6 · slider z podglądem, kalkulator, dema, schematy, formularz */
(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
R.classList.add('js');requestAnimationFrame(()=>requestAnimationFrame(()=>R.classList.add('ready')));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fmt=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,' ');

/* pasek górny */
const bar=$('#top-bar'),lts=$$('.lt'),tm=$('meta[name=theme-color]');let tk=false;
const onS=()=>{bar.classList.toggle('scrolled',scrollY>30);
  const y=bar.offsetHeight/2,on=lts.some(s=>{const r=s.getBoundingClientRect();return r.top<=y&&r.bottom>=y});
  if(on!==bar.classList.contains('lt')){bar.classList.toggle('lt',on);if(tm)tm.content=on?'#efece6':'#141413'}tk=false};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();

/* slider: przewijanie przesuwa pozycje, środkowa jest aktywna, jej treść stoi obok */
const wheels=$$('.wheel').map(w=>{
  const items=[...w.querySelectorAll('.w-item')],n=items.length,pvs=[...w.querySelectorAll('.pv')];w.style.setProperty('--n',n);
  for(let i=0;i<n;i++){const s=document.createElement('i');s.className='snap';s.style.top=`calc(${i} * var(--step))`;w.appendChild(s)}
  const o={w,items,pvs,n,cur:0,active:-1};
  items.forEach((it,i)=>{const t=it.querySelector('.w-t');
    t.addEventListener('click',e=>{if(i!==o.active){e.preventDefault();goTo(o,i)}else if(!it.dataset.href)e.preventDefault()});
    t.addEventListener('focus',()=>{if(i!==o.active)goTo(o,i,true)})});
  return o});
const top=el=>el.getBoundingClientRect().top+scrollY;
const stepPx=o=>(o.w.offsetHeight-innerHeight)/Math.max(1,o.n-1);
function goTo(o,i,instant){scrollTo({top:top(o.w)+i*stepPx(o),behavior:instant||reduce?'auto':'smooth'})}
const gap=()=>innerWidth<760?innerHeight*.1:Math.min(Math.max(innerHeight*.15,80),150);
let running=false;
function frame(){
  let again=false;
  wheels.forEach(o=>{
    const len=o.w.offsetHeight-innerHeight,p=len>0?Math.min(Math.max((scrollY-top(o.w))/len,0),1)*(o.n-1):0;
    o.cur+=reduce?(p-o.cur):(p-o.cur)*.14;if(Math.abs(p-o.cur)>.0005)again=true;else o.cur=p;
    const G=gap(),a=Math.round(o.cur);
    o.items.forEach((it,i)=>{const d=i-o.cur,ad=Math.abs(d);
      const sc=1-Math.min(ad,3)*.17,op=ad>2.4?0:Math.max(0,1-ad*.6);
      it.style.transform=`translate3d(0,calc(${(d*G).toFixed(2)}px - 50%),0) scale(${sc.toFixed(4)})`;it.style.opacity=op.toFixed(3);
      it.style.visibility=op<.02?'hidden':'';it.style.transformOrigin='left center'});
    if(a!==o.active){o.items.forEach((it,i)=>it.classList.toggle('on',i===a));o.pvs.forEach((p,i)=>p.classList.toggle('on',i===a));o.active=a;fit(o)}});
  if(again)requestAnimationFrame(frame);else running=false}
/* podgląd zawsze mieści się w oknie: w razie potrzeby lekko się zmniejsza */
function fit(o){const pv=o.pvs[o.active],box=o.w.querySelector('.w-pv');if(!pv||!box)return;
  const mob=innerWidth<760,avail=mob?innerHeight*(1-.42)-24:innerHeight-150,h=pv.offsetHeight;
  box.style.setProperty('--fit',h>avail?Math.max(.6,avail/h).toFixed(3):1)}
addEventListener('resize',()=>wheels.forEach(fit));
const kick=()=>{if(!running){running=true;requestAnimationFrame(frame)}};
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);kick();

/* kalkulator ceny strony */
const calc=$('#calc');
if(calc){
  const pages=$('#c-pages'),po=$('#c-pages-o'),tot=$('#c-total'),mon=$('#c-month'),list=$('#c-list'),wk=$('#c-weeks'),send=$('#c-send');let last=0,anim;
  /* jedna linijka objaśnienia pod opcjami: zaznaczona albo wskazana */
  const desc=pv=>{const d=pv.querySelector('.opt-d');if(!d)return null;return d};
  calc.querySelectorAll('.pv').forEach(pv=>{const d=desc(pv);if(!d||d.classList.contains('on'))return;
    const show=l=>{d.textContent=l?l.dataset.d:'';};const cur=()=>{const c=[...pv.querySelectorAll('.opt')].filter(l=>l.querySelector('input').checked);show(c[c.length-1])};
    pv.querySelectorAll('.opt').forEach(l=>{l.addEventListener('mouseenter',()=>show(l));l.addEventListener('mouseleave',cur);l.querySelector('input').addEventListener('change',()=>show(l))});cur()});
  /* pasek z ceną widoczny tylko przy kalkulatorze */
  const cb=$('#cbar');if(cb)new IntersectionObserver(es=>cb.classList.toggle('on',es[0].isIntersecting),{rootMargin:'-30% 0px -30% 0px'}).observe(calc);
  const upd=()=>{
    const typ=calc.querySelector('[name=typ]:checked'),op=calc.querySelector('[name=opieka]:checked'),ex=[...calc.querySelectorAll('.chk input:checked')];
    const np=+pages.value;po.textContent=np;
    const rows=[[typ.dataset.l,+typ.value]];if(np)rows.push([`${np} ${np===1?'podstrona':np<5?'podstrony':'podstron'}`,np*400]);
    ex.forEach(x=>rows.push([x.dataset.l,+x.value]));
    const sum=rows.reduce((a,r)=>a+r[1],0),weeks=+typ.dataset.w+Math.ceil(np/4)+ex.reduce((a,x)=>a+ +x.dataset.w,0)*.5;
    if(list)list.innerHTML=rows.map(r=>`<li><span>${r[0]}</span><span>${fmt(r[1])} zł</span></li>`).join('');
    mon.textContent=+op.value?`+ opieka ${op.value} zł / mies.`:'';
    const w=Math.round(weeks);wk.textContent=`ok. ${w} ${w<5?'tygodnie':'tygodni'}`;
    cancelAnimationFrame(anim);const from=last,t0=performance.now();last=sum;
    const step=t=>{const k=Math.min(1,(t-t0)/450),e=1-Math.pow(1-k,3);tot.textContent=fmt(Math.round(from+(sum-from)*e));if(k<1)anim=requestAnimationFrame(step)};
    if(reduce)tot.textContent=fmt(sum);else anim=requestAnimationFrame(step);
    calc._summary=`Wycena z kalkulatora: ${rows.map(r=>r[0]+' ('+fmt(r[1])+' zł)').join(', ')}. Razem ok. ${fmt(sum)} zł netto${+op.value?', '+op.dataset.l.toLowerCase()+' '+op.value+' zł/mies.':''}.`};
  calc.addEventListener('input',upd);calc.addEventListener('change',upd);upd();
  send.addEventListener('click',()=>{const m=$('#f-msg');if(m)m.value=calc._summary+'\n\n'+m.value.replace(/^Wycena z kalkulatora:.*\n*/,'')});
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
  const cycle=()=>{d.classList.add('pop');t=setTimeout(()=>{d.classList.remove('pop');t=setTimeout(()=>{k=(k+1)%words.length;card.querySelector('b').textContent=words[k][0];card.querySelector('.fc-tr').textContent=words[k][1];cycle()},900)},2600)};
  new IntersectionObserver(es=>{if(es[0].isIntersecting){if(!t)cycle()}else{clearTimeout(t);t=0;d.classList.remove('pop')}},{threshold:.4}).observe(d)});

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

/* formularz: mailto */
document.addEventListener('submit',e=>{const f=e.target;if(f.id!=='form')return;e.preventDefault();
  const d=new FormData(f),imie=(d.get('imie')||'').trim(),stt=f.querySelector('.fnote');
  if(!imie){stt.textContent='Wpisz imię, żebym wiedział, jak się zwracać.';f.imie.focus();return}
  const body=`Cześć, tu ${imie}.\n\n${(d.get('wiadomosc')||'').trim()}\n\nKontakt: ${(d.get('kontakt')||'').trim()}`;
  location.href=`mailto:eyeamadrian@gmail.com?subject=${encodeURIComponent('Wycena: '+imie)}&body=${encodeURIComponent(body)}`;
  stt.textContent='Otwieram pocztę z gotową wiadomością.'});
})();
