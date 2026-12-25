(function(){
function q(li){var b=li.querySelector('b').textContent,t=li.querySelector('.t').textContent.replace(/\([^)]*\)/g,' ').replace(/[«»"]/g,'');return ('__WHO__ '+b.replace('sin HWV','')+' '+t).replace(/\s+/g,' ').trim();}
function open(li){var x=li.querySelector('.ls');if(x){x.hidden=!x.hidden;li.classList.toggle('open',!x.hidden);return;}
 var s=encodeURIComponent(q(li));x=document.createElement('span');x.className='ls';
 [['YouTube','https://www.youtube.com/results?search_query='],['Spotify','https://open.spotify.com/search/'],['YouTube Music','https://music.youtube.com/search?q=']].forEach(function(p){var a=document.createElement('a');a.href=p[1]+s;a.target='_blank';a.rel='noopener';a.textContent='▶ '+p[0];x.appendChild(a);});
 li.appendChild(x);li.classList.add('open');}
document.querySelectorAll('ul.c>li').forEach(function(li){li.tabIndex=0;});
document.addEventListener('click',function(e){if(e.target.closest('a'))return;var li=e.target.closest('ul.c>li');if(li)open(li);});
document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.matches('ul.c>li')){e.preventDefault();open(e.target);}});
function n(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
var f=document.getElementById('f'),d=document.getElementById('d');
function run(){var t=n(f.value.trim()),hd=d&&!d.checked;
 document.querySelectorAll('ul.c>li').forEach(function(li){var ok=(!t||n(li.textContent).indexOf(t)>=0)&&!(hd&&li.classList.contains('d'));li.classList.toggle('hide',!ok);});
 document.querySelectorAll('section').forEach(function(s){s.classList.toggle('hide',!s.querySelector('ul.c>li:not(.hide)'));});}
if(f){f.addEventListener('input',run);if(d)d.addEventListener('change',run);}
var g=document.getElementById('g');if(!g)return;
var data=null,res=document.getElementById('res');
function E(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function show(){var t=n(g.value.trim());if(t.length<2){res.innerHTML='';return;}
 var out=[],c=0;for(var i=0;i<data.length&&c<60;i++){var r=data[i];if(n(r[0]+' '+r[1]+' '+r[2]).indexOf(t)>=0){c++;out.push('<li tabindex="0"'+(r[4]?' class="d"':'')+'><b>'+E(r[0])+'</b><span class="t">'+E(r[1])+'</span><span class="k">'+E(r[2])+'</span><span class="f"><a href="'+E(r[3])+'.html">'+E(r[5])+'</a></span></li>');}}
 res.innerHTML=out.length?out.join(''):'<li>Nada encontrado.</li>';}
g.addEventListener('input',function(){if(data){show();return;}res.innerHTML='<li>Cargando el catálogo…</li>';
 fetch('catalogo.json').then(function(r){return r.json();}).then(function(j){data=j;show();}).catch(function(){res.innerHTML='<li>No se pudo cargar el catálogo.</li>';});});
})();