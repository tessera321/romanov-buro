<script id="pf-tabbar">(function(){var t=document.getElementById('pfTabs');if(!t)return;var b=document.createElement('div');b.className='pf-tabbar';b.setAttribute('aria-hidden','true');b.innerHTML='<i></i>';t.parentNode.insertBefore(b,t.nextSibling);var th=b.firstChild,last=0;
function up(){var sw=t.scrollWidth,cw=t.clientWidth,ov=sw>cw+2;b.hidden=!ov;t.classList.toggle('pf-more-r',ov&&t.scrollLeft+cw<sw-2);t.classList.toggle('pf-more-l',ov&&t.scrollLeft>2);if(ov){th.style.width=(cw/sw*100)+'%';th.style.left=(t.scrollLeft/sw*100)+'%';}}
t.addEventListener('scroll',up,{passive:true});addEventListener('resize',up);addEventListener('load',up);new MutationObserver(up).observe(t,{childList:true});up();
var d=null;t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||t.scrollWidth<=t.clientWidth+2)return;d={x:e.clientX,s:t.scrollLeft,m:false};});
addEventListener('pointermove',function(e){if(!d)return;var dx=e.clientX-d.x;if(Math.abs(dx)>5)d.m=true;if(d.m)t.scrollLeft=d.s-dx;});
addEventListener('pointerup',function(){if(d&&d.m)last=Date.now();d=null;});
t.addEventListener('click',function(e){if(Date.now()-last<250){e.stopPropagation();e.preventDefault();}},true);
b.addEventListener('pointerdown',function(e){var r=b.getBoundingClientRect();function mv(ev){t.scrollLeft=(ev.clientX-r.left)/r.width*t.scrollWidth-t.clientWidth/2;}mv(e);try{b.setPointerCapture(e.pointerId);}catch(x){}b.onpointermove=mv;b.onpointerup=b.onpointercancel=function(){b.onpointermove=null;};});})();</script>
