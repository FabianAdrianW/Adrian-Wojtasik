/* Realizacje: podgląd całej strony w warstwie (jak na mogetopomoge.pl) */
(function(){
  var d=document,root=d.documentElement,cs=d.getElementById('cs');if(!cs)return;
  var items=[].slice.call(cs.querySelectorAll('.cs-item')),cur=-1,last=null;
  /* Góra każdej strony (mały plik) jest pobrana z wyprzedzeniem i widać ją od razu po kliknięciu strzałki.
     Cała strona dociąga się pod spodem: najpierw oglądana, potem sąsiednie. */
  var save=navigator.connection&&navigator.connection.saveData,small=innerWidth<=760,tops={},full={};
  var top=function(i){if(tops[i])return tops[i];var it=items[i];if(!it)return Promise.resolve();
    return tops[i]=Promise.all([].map.call(it.querySelectorAll('.win-view'),function(v){
      var m=/url\(["']?([^"')]+)/.exec(v.style.getPropertyValue(small?'--gs':'--g'));if(!m)return;
      var im=new Image();im.src=m[1];it._t=(it._t||[]).concat(im);return im.decode?im.decode().catch(function(){}):0}))};
  var whole=function(i){if(full[i])return full[i];var it=items[i];if(!it)return Promise.resolve();
    return full[i]=Promise.all([].map.call(it.querySelectorAll('.win-view img'),function(im){im.loading='eager';
      return im.complete&&im.naturalWidth?0:new Promise(function(r){im.addEventListener('load',r,{once:true});im.addEventListener('error',r,{once:true})})}))};
  var near=function(i){top(i);top(i+1);top(i-1);whole(i).then(function(){if(cur===i&&!save)whole(i+1).then(function(){if(cur===i)whole(i-1)})})};
  var ahead=function(){var k=0;(function step(){if(k<items.length)top(k++).then(step)})()};
  var show=function(i,push){
    if(i<0||i>=items.length)return;
    items.forEach(function(it,k){it.hidden=k!==i});
    cur=i;var it=items[i];it.scrollTop=0;near(i);
    d.getElementById('csN').textContent=String(i+1).padStart(2,'0')+' / '+String(items.length).padStart(2,'0');
    d.getElementById('csMeta').textContent=it.getAttribute('data-meta');
    var bgs=cs.querySelectorAll('.cs-bg img'),on=cs.querySelector('.cs-bg img.on'),nx=bgs[0]===on?bgs[1]:bgs[0],src=it.getAttribute('data-bg');
    if(!on||on.getAttribute('src')!==src){nx.src=src;nx.classList.add('on');if(on)on.classList.remove('on')}
    d.getElementById('csPrev').disabled=i===0;d.getElementById('csNext').disabled=i===items.length-1;
    if(!cs.open){if(cs.showModal)cs.showModal();else cs.setAttribute('open','');root.classList.add('cs-open')}
    var h='#'+it.dataset.slug;if(location.hash!==h)history[push?'pushState':'replaceState'](null,'',h);
  };
  var idx=function(s){for(var k=0;k<items.length;k++)if(items[k].dataset.slug===s)return k;return -1};
  var close=function(){if(cs.open)cs.close()};
  cs.addEventListener('close',function(){root.classList.remove('cs-open');cur=-1;if(location.hash)history.replaceState(null,'',location.pathname);if(last)last.focus()});
  d.querySelectorAll('[data-case]').forEach(function(a){['pointerenter','focus','touchstart'].forEach(function(t){a.addEventListener(t,function(){var k=idx(a.dataset.case);top(k);if(!save)whole(k)},{passive:true,once:true})});a.addEventListener('click',function(e){var k=idx(a.dataset.case);if(k<0)return;e.preventDefault();last=a;show(k,true)})});
  d.querySelectorAll('.rl-wheel .w-item').forEach(function(li){li.querySelector('.w-t').addEventListener('click',function(){if(!li.classList.contains('on'))return;var k=idx(li.id.slice(2));if(k>=0){last=li.querySelector('.w-t');show(k,true)}})});
  d.getElementById('csX').addEventListener('click',close);
  d.getElementById('csPrev').addEventListener('click',function(){show(cur-1,false)});
  d.getElementById('csNext').addEventListener('click',function(){show(cur+1,false)});
  cs.addEventListener('keydown',function(e){if(e.target.closest('input,textarea'))return;
    if(e.key==='ArrowRight'&&!e.target.closest('.win-view'))show(cur+1,false);
    if(e.key==='ArrowLeft'&&!e.target.closest('.win-view'))show(cur-1,false)});
  var fromHash=function(){var k=idx(location.hash.slice(1));if(k>=0)show(k,false);else close()};
  var idle=function(){(window.requestIdleCallback||setTimeout)(ahead)};if(!save){if(d.readyState==='complete')idle();else addEventListener('load',idle)}
  addEventListener('popstate',fromHash);if(location.hash)fromHash();
  cs.querySelectorAll('.win-view').forEach(function(v){v.addEventListener('scroll',function(){if(v.scrollTop>40)v.closest('.win').classList.add('scrolled')},{passive:true})});
  /* „Przewiń” wygląda jak przycisk, więc nim jest */
  cs.querySelectorAll('.hint').forEach(function(b){b.addEventListener('click',function(){var v=b.parentNode.querySelector('.win-view:not([hidden])');v.scrollBy({top:v.clientHeight*.8,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})})});
  cs.querySelectorAll('.tabs').forEach(function(t){var bs=t.querySelectorAll('button');
    bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){var on=x===b;x.setAttribute('aria-selected',on);d.getElementById(x.getAttribute('aria-controls')).hidden=!on})})})});
  d.querySelectorAll('.more-btn').forEach(function(b){var lbl=b.firstChild,orig=lbl&&lbl.nodeType===3?lbl.textContent:null;
    b.addEventListener('click',function(){var t=d.getElementById(b.getAttribute('aria-controls')),o=b.getAttribute('aria-expanded')!=='true';
      b.setAttribute('aria-expanded',o);t.classList.toggle('open',o);if(orig)lbl.textContent=o?'Zwiń':orig})});
})();
