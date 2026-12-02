<script id="eng-car">(function(){var col=document.querySelector('.eng:not(.furn) .eng-col');if(!col)return;
var w=document.createElement('div');w.className='eng-car';col.parentNode.insertBefore(w,col);w.appendChild(col);
var nav=document.createElement('div');nav.className='eng-car-nav';
nav.innerHTML='<button type="button" class="arrow-btn" aria-label="Предыдущее фото"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M15 18l-6-6 6-6"/></svg></button><button type="button" class="arrow-btn" aria-label="Следующее фото"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M9 18l6-6-6-6"/></svg></button><span class="eng-car-count"></span>';
w.appendChild(nav);var b=nav.querySelectorAll('button'),cnt=nav.querySelector('.eng-car-count'),sl=[].slice.call(col.querySelectorAll('.eng-t'));
function step(){return sl.length>1?sl[1].offsetLeft-sl[0].offsetLeft:col.clientWidth;}
function idx(){return Math.round(col.scrollLeft/step());}
function per(){return Math.max(1,Math.round(col.clientWidth/step()));}
function up(){var i=idx(),p=per(),n=sl.length,last=Math.min(n,i+p);cnt.textContent=(p>1?(i+1)+'–'+last:(i+1))+' / '+n;b[0].disabled=i<=0;b[1].disabled=col.scrollLeft+col.clientWidth>=col.scrollWidth-4;}
function go(d){var i=Math.max(0,Math.min(sl.length-1,idx()+d));col.scrollTo({left:sl[i].offsetLeft-sl[0].offsetLeft,behavior:'smooth'});}
b[0].addEventListener('click',function(){go(-1);});b[1].addEventListener('click',function(){go(1);});
col.addEventListener('scroll',function(){clearTimeout(col._t);col._t=setTimeout(up,60);},{passive:true});addEventListener('resize',up);addEventListener('load',up);up();})();</script>
<script id="ds-gal">(function(){var c=document.querySelector('.design2 .design-collage');if(!c)return;var ph=[].slice.call(c.querySelectorAll(':scope > .photo'));if(ph.length<2)return;
var t=document.createElement('div');t.className='ds-thumbs';
ph.forEach(function(p,i){var u=p.getAttribute('data-bg')||'';if(!u){var m=(p.style.backgroundImage||'').match(/url\(["']?([^"')]+)/);u=m?m[1]:'';}
var btn=document.createElement('button');btn.type='button';btn.setAttribute('aria-label','Показать: '+(p.getAttribute('aria-label')||('фото '+(i+1))));btn.setAttribute('aria-pressed',i===0?'true':'false');if(u)btn.style.backgroundImage='url('+u+')';
btn.addEventListener('click',function(){ph.forEach(function(q,k){q.classList.toggle('ds-on',k===i);});[].forEach.call(t.children,function(x,k){x.setAttribute('aria-pressed',k===i?'true':'false');});var pu=p.getAttribute('data-bg');if(pu&&!p.style.backgroundImage){p.style.backgroundImage='url('+pu+')';}});
t.appendChild(btn);});ph[0].classList.add('ds-on');c.appendChild(t);})();</script>
