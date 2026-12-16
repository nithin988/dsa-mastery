/* hub page: per-course progress and "continue" links, from the two separate progress stores */
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
var th=ls('dsa-theme');if(th)document.documentElement.dataset.theme=th;
$('#b-theme').onclick=function(){var d=document.documentElement,dark=d.dataset.theme==='dark';d.dataset.theme=dark?'light':'dark';ls('dsa-theme',d.dataset.theme)};
function read(k){try{return JSON.parse(ls(k)||'{}')}catch(e){return {}}}
function course(pid,list,store,lastKey,dir,noun){
  var prog=read(store),total=0,solved=0;
  list.forEach(function(t){var n=0;Object.keys(prog).forEach(function(k){if(k.indexOf(t.id+'-')===0)n++});t.solved=n;total+=t.total;solved+=Math.min(n,t.total)});
  var pct=total?Math.round(100*solved/total):0,st=$('#st-'+pid);
  $('#m-'+pid).style.width=pct+'%';
  $('#t-'+pid).textContent=solved===0?'Not started':solved+' of '+total+' '+noun+' ('+pct+'%)';
  st.textContent=solved===0?'Not started':pct>=100?'Done':'In progress';st.className='st '+(solved===0?'':pct>=100?'done':'doing');
  var last=ls(lastKey),lt=list.filter(function(t){return t.file===last})[0];
  if(lt){var nx=lt.solved>=lt.total?list[list.indexOf(lt)+1]:lt;if(nx){var a=$('#cont-'+pid);a.href=dir+nx.file+'.html';$('span',a).textContent=(lt.solved>=lt.total?'Next: ':'Continue: ')+nx.num+' '+nx.title;a.hidden=false;$('#open-'+pid).classList.remove('pri');a.classList.add('pri')}}
}
course('dsa',window.HUB_DSA||[],'dsa-progress','dsa-last','topics/','problems solved');
course('sys',window.HUB_SYS||[],'sys-progress','sys-last','systems/','steps done');
function share(btn){var url=location.href.split('#')[0],lab=$('span',btn);
 function done(){var old=lab.textContent;lab.textContent='Link copied';setTimeout(function(){lab.textContent=old},1600)}
 if(navigator.share){navigator.share({title:'Dry Run',text:'Free study courses for engineers: DSA, Linux, Git, troubleshooting and system design.',url:url}).catch(function(){})}
 else if(navigator.clipboard){navigator.clipboard.writeText(url).then(done,function(){})}}
$$('[data-share]').forEach(function(b){b.onclick=function(){share(b)}});

/* "Find the pattern": scores the typed question against each pattern's cue words and phrases (offline, no network) */
(function(){var P=window.HUB_PAT||[],inp=document.getElementById('f-q');if(!inp)return;
 var STOP='the,an,of,in,on,to,for,and,or,with,that,this,from,into,by,is,are,be,as,at,it,its,you,your,how,what,given,return,write,function,program,problem,question,want,can,there,which,their,them,than,then,also,using,use,where,when'.split(',');
 function stem(w){return w.length>4?w.replace(/(ing|ed|es|s)$/,''):w}
 function words(t){return (t.toLowerCase().match(/[a-z0-9]+/g)||[]).filter(function(w){return w.length>2&&STOP.indexOf(w)<0})}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 P.forEach(function(p){p.set={};words(p.cues+' '+p.name).forEach(function(w){p.set[stem(w)]=1});p.phr=p.cues.split(';').map(function(x){return x.trim().toLowerCase()}).filter(Boolean)});
 function score(q){var low=q.toLowerCase(),orig={};words(q).forEach(function(w){orig[stem(w)]=w});var ks=Object.keys(orig);
  return P.map(function(p){var hit=ks.filter(function(k){return p.set[k]}),s=hit.length;
   p.phr.forEach(function(ph){if(ph.length>3&&low.indexOf(ph)>-1)s+=4;else{var pt=words(ph).map(stem);if(pt.length>1&&pt.every(function(w){return orig[w]}))s+=2}});
   return{p:p,s:s,hit:hit.map(function(k){return orig[k]})}}).filter(function(r){return r.s>0}).sort(function(a,b){return b.s-a.s||b.p.n-a.p.n}).slice(0,3)}
 function render(q){var out=document.getElementById('f-out');if(!q.trim()){out.innerHTML='';return}
  var r=score(q);if(!r.length){out.innerHTML='<p class="f-none">No pattern stands out yet. Say what the question asks for (sorted, shortest, all combinations, k-th, prerequisites) or give the constraints.</p>';return}
  out.innerHTML=r.map(function(x,i){var p=x.p;return '<article class="f-card'+(i?'':' top')+'"><header><h3>'+esc(p.name)+'</h3>'+(x.hit.length?'<span class="f-why">'+x.hit.slice(0,5).map(function(w){return '<mark>'+esc(w)+'</mark>'}).join(' ')+'</span>':'')+'</header><p class="f-dec">'+esc(p.decide)+'</p>'+(i?'':'<dl><dt>Template</dt><dd>'+esc(p.tpl)+'</dd><dt>Say out loud</dt><dd>'+esc(p.cx)+'</dd></dl>')+'<footer><a href="topics/'+p.f+'.html">Learn it in '+esc(p.tn)+'</a><a href="amazon.html?p='+p.k+'#bank">'+p.n+' Amazon questions</a></footer></article>'}).join('')}
 var EX=['Find two numbers in a sorted array that add up to a target','Shortest path from the top-left to the bottom-right of a grid','Number of ways to climb n stairs','Return all subsets of a list','K largest elements in a stream','Order the courses given their prerequisites','Longest substring without repeating characters'],ex=document.getElementById('f-ex');
 EX.forEach(function(t){var b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=function(){inp.value=t;render(t)};ex.appendChild(b)});
 document.getElementById('finder').onsubmit=function(e){e.preventDefault();render(inp.value)};
 inp.addEventListener('input',function(){render(inp.value)});
 inp.value=EX[0];render(EX[0]);
})();
/* Hero trace: a dry run of two pointers on a sorted array, looping. Static when motion is reduced. */
(function(){
 var f=document.getElementById('trace');if(!f)return;
 var steps=[[0,3,'2 + 15 = 17, over 9: move <b>r</b> left'],[0,2,'2 + 11 = 13, over 9: move <b>r</b> left'],[0,1,'2 + 7 = 9: <b>found</b>']];
 var cells=f.querySelectorAll('.tr-c'),s=f.querySelector('.tr-s'),i=0,t=0;
 function show(n){var st=steps[n];f.style.setProperty('--l',st[0]);f.style.setProperty('--r',st[1]);
  f.querySelector('.tr-p.l').style.setProperty('--p',st[0]);f.querySelector('.tr-p.r').style.setProperty('--p',st[1]);
  cells.forEach(function(c,k){c.classList.toggle('on',k===st[0]||k===st[1])});
  if(n===steps.length-1)f.setAttribute('data-found','');else f.removeAttribute('data-found');
  s.innerHTML=st[2]}
 var mq=matchMedia('(prefers-reduced-motion: reduce)');
 function tick(){i=(i+1)%steps.length;show(i);t=setTimeout(tick,i===steps.length-1?2600:1500)}
 function run(){clearTimeout(t);if(mq.matches||document.hidden){show(steps.length-1);return}i=0;show(0);t=setTimeout(tick,1500)}
 document.addEventListener('visibilitychange',run);mq.addEventListener('change',run);run();
})();
