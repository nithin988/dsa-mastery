/* left section rail: mobile drawer behaviour (desktop is pure CSS: hover or focus expands it) */
(function(){var r=document.getElementById('rail'),b=document.getElementById('b-rail'),bd=document.getElementById('rail-bd');if(!r)return;
 function open(o){r.classList.toggle('open',o);if(bd)bd.hidden=!o;if(b)b.setAttribute('aria-expanded',o?'true':'false')}
 if(b)b.onclick=function(){open(!r.classList.contains('open'))};
 if(bd)bd.onclick=function(){open(false)};
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&r.classList.contains('open')){open(false);if(b)b.focus()}});
 r.addEventListener('click',function(e){if(e.target.closest('a')&&innerWidth<=1020)open(false)});
})();

/* density switch: short view by default, "Show all details" opens every folded explanation */
(function(){var b=document.getElementById('b-density');if(!b)return;var K='sys-density';
 function apply(on,save){document.body.classList.toggle('full',on);b.setAttribute('aria-pressed',on?'true':'false');
  b.firstChild.textContent=on?'Short view':'Show all details';b.classList.toggle('on',on);
  [].forEach.call(document.querySelectorAll('details.more'),function(d){d.open=on});
  if(save)try{localStorage.setItem(K,on?'full':'short')}catch(e){}}
 b.onclick=function(){apply(!document.body.classList.contains('full'),true)};
 var v=null;try{v=localStorage.getItem(K)}catch(e){}
 if(v==='full')apply(true,false);
 window.addEventListener('beforeprint',function(){[].forEach.call(document.querySelectorAll('details'),function(d){d.open=true})});
})();

/* left menu: expanded by default on wide screens, collapsible; fold-out trees, search, current page */
(function(){var r=document.getElementById('rail');if(!r)return;
 var b=document.getElementById('rail-pin'),K='rail-pin';
 function ap(on,save){document.body.classList.toggle('rail-pinned',on);if(b){b.setAttribute('aria-pressed',on?'true':'false');var l=b.querySelector('.l');if(l)l.textContent=on?'Collapse menu':'Expand menu'}if(save)try{localStorage.setItem(K,on?'1':'0')}catch(e){}}
 if(b)b.onclick=function(){ap(!document.body.classList.contains('rail-pinned'),true)};
 var v=null;try{v=localStorage.getItem(K)}catch(e){}ap(v===null?innerWidth>=1100:v==='1',false);
 [].forEach.call(r.querySelectorAll('.rail-tog'),function(t){t.onclick=function(){var tr=t.closest('.rail-tree'),o=!tr.classList.contains('open');tr.classList.toggle('open',o);t.setAttribute('aria-expanded',o?'true':'false')}});
 var here=location.pathname.split('/').pop()||'index.html';
 [].forEach.call(r.querySelectorAll('.rail-sub a'),function(a){var h=(a.getAttribute('href')||'').split('#')[0].split('/').pop();if(h===here&&!/#/.test(a.getAttribute('href')||'')){a.setAttribute('aria-current','page');var tr=a.closest('.rail-tree');if(tr){tr.classList.add('open');var t=tr.querySelector('.rail-tog');if(t)t.setAttribute('aria-expanded','true')}a.scrollIntoView({block:'nearest'})}});
 var q=document.getElementById('rail-q'),none=r.querySelector('.rail-none');
 if(q)q.addEventListener('input',function(){var t=q.value.toLowerCase().trim(),n=0;r.classList.toggle('searching',!!t);
  [].forEach.call(r.querySelectorAll('[data-s]'),function(a){var m=!t||a.dataset.s.indexOf(t)>-1;a.classList.toggle('nomatch',!m);if(m&&t)n++});
  [].forEach.call(r.querySelectorAll('.rail-tree'),function(tr){var any=!!tr.querySelector('.rail-sub [data-s]:not(.nomatch)')&&!!t;tr.classList.toggle('hit',any)});
  [].forEach.call(r.querySelectorAll('.rail-g,.rail-ph'),function(g){g.classList.toggle('nomatch',!!t)});
  if(none)none.hidden=!(t&&!n)});
})();
