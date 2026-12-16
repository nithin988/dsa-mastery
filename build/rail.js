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

/* command palette: Ctrl/Cmd+K or "/" . Index is built from the menu itself, so it always matches the site. */
(function(){var rail=document.getElementById('rail');if(!rail)return;var K='pal-recent',box,list,inp,items=[],sel=0,shown=[];
 function build(){var out=[],seen={};[].forEach.call(rail.querySelectorAll('a[href]'),function(a){
   var href=a.href;if(seen[href]||/^https?:\/\/(?!localhost|127\.)/.test(href)&&href.indexOf(location.origin)!==0)return;seen[href]=1;
   var t=(a.getAttribute('data-t')||a.textContent).replace(/\s+/g,' ').trim();if(!t)return;
   var tree=a.closest('.rail-tree'),g='Pages';if(tree){var h=tree.querySelector('.rail-i');g=h?h.textContent.replace(/\s+/g,' ').trim():g}
   else{var p=a;while(p&&!(p.previousElementSibling&&p.previousElementSibling.classList&&p.previousElementSibling.classList.contains('rail-g')))p=p.previousElementSibling||null;}
   out.push({t:t,g:g,u:href})});
  if(window.HUB_PAT)window.HUB_PAT.forEach(function(p){out.push({t:p.name,g:'Patterns',u:new URL('amazon.html?p='+p.k+'#bank',rail.querySelector('a[href$="amazon.html"]')?rail.querySelector('a[href$="amazon.html"]').href:location.href).href})});
  return out}
 function mk(){box=document.createElement('div');box.className='pal';box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label','Jump to');
  box.innerHTML='<div class="pal-box"><div class="pal-in"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="7" cy="7" r="4.5"/><path d="M10.5 10.5 14 14"/></svg><input type="text" placeholder="Jump to a topic, chapter or pattern" aria-label="Jump to" autocomplete="off" spellcheck="false"></div><div class="pal-list" role="listbox"></div><div class="pal-ft"><span><kbd>&uarr;</kbd> <kbd>&darr;</kbd> move</span><span><kbd>Enter</kbd> open</span><span><kbd>Esc</kbd> close</span></div></div>';
  document.body.appendChild(box);list=box.querySelector('.pal-list');inp=box.querySelector('input');
  box.addEventListener('mousedown',function(e){if(e.target===box)close()});
  inp.addEventListener('input',function(){sel=0;render()});
  inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){sel=Math.min(shown.length-1,sel+1);mark(true);e.preventDefault()}else if(e.key==='ArrowUp'){sel=Math.max(0,sel-1);mark(true);e.preventDefault()}else if(e.key==='Enter'&&shown[sel]){go(shown[sel])}else if(e.key==='Escape')close()});
  list.addEventListener('click',function(e){var a=e.target.closest('.pal-it');if(a)go(shown[+a.dataset.i])})}
 function esc(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
 function recent(){try{return JSON.parse(localStorage.getItem(K)||'[]')}catch(e){return[]}}
 function go(it){try{var r=recent().filter(function(u){return u!==it.u});r.unshift(it.u);localStorage.setItem(K,JSON.stringify(r.slice(0,5)))}catch(e){}location.href=it.u}
 function render(){var q=inp.value.trim().toLowerCase(),ws=q.split(/\s+/).filter(Boolean),res;
  if(!ws.length){var rc=recent();res=rc.map(function(u){return items.filter(function(i){return i.u===u})[0]}).filter(Boolean).map(function(i){return{i:i,h:'Recent'}});
   if(!res.length)res=items.slice(0,9).map(function(i){return{i:i,h:'Suggested'}})}
  else{res=items.map(function(i){var s=(i.t+' '+i.g).toLowerCase(),sc=0;for(var k=0;k<ws.length;k++){var ix=s.indexOf(ws[k]);if(ix<0)return null;sc+=ix===0?0:(s.charAt(ix-1)===' '?1:3)}return{i:i,s:sc+i.t.length/100,h:null}}).filter(Boolean).sort(function(a,b){return a.s-b.s}).slice(0,30)}
  shown=res.map(function(r){return r.i});var h='',last='';
  res.forEach(function(r,n){var g=r.h||r.i.g;if(g!==last){h+='<div class="pal-g">'+esc(g)+'</div>';last=g}
   var t=esc(r.i.t);ws.forEach(function(w){t=t.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>')});
   h+='<a class="pal-it" role="option" data-i="'+n+'" href="'+r.i.u+'">'+t+(r.h?'<small>'+esc(r.i.g)+'</small>':'')+'</a>'});
  list.innerHTML=h||'<div class="pal-none">Nothing matches. Try a shorter word.</div>';list.querySelectorAll('.pal-it').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault()})});mark(false)}
 function mark(scroll){var els=list.querySelectorAll('.pal-it');for(var i=0;i<els.length;i++)els[i].setAttribute('aria-selected',i===sel?'true':'false');if(scroll&&els[sel])els[sel].scrollIntoView({block:'nearest'})}
 var prev=null;function open(){if(!box)mk();if(!items.length)items=build();prev=document.activeElement;box.hidden=false;inp.value='';sel=0;render();inp.focus()}
 function close(){if(box){box.hidden=true;if(prev&&prev.focus)prev.focus()}}
 document.addEventListener('keydown',function(e){var t=e.target,typing=t&&/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t&&t.isContentEditable;
  if((e.key==='k'||e.key==='K')&&(e.ctrlKey||e.metaKey)){e.preventDefault();box&&!box.hidden?close():open()}else if(e.key==='/'&&!typing&&!e.ctrlKey&&!e.metaKey){e.preventDefault();open()}});
 var bar=document.querySelector('.bar-in'),th=document.getElementById('b-theme')||bar&&bar.querySelector('[aria-label*="theme" i]');
 if(bar){var b=document.createElement('button');b.type='button';b.className='pal-open';b.setAttribute('aria-label','Search and jump to a page');
  b.innerHTML='<svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="7" cy="7" r="4.5"/><path d="M10.5 10.5 14 14"/></svg><span>Jump to</span><kbd>Ctrl K</kbd>';
  b.onclick=open;var acts=bar.querySelector('.acts,.bar-r,.bar-act');if(acts)acts.insertBefore(b,acts.firstChild);else if(th&&th.parentNode)th.parentNode.insertBefore(b,th);else bar.appendChild(b)}
})();
