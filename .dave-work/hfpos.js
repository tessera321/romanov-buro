<script id="hf-pos">(function(){var ph=document.querySelector('.hero-apt'),c=ph&&ph.querySelector('.hero-founder'),im=ph&&ph.querySelector('img');if(!c||!im)return;
var PX=1170/1672,PY=560/941,P=['left','top','right','bottom'];
function pos(){if(innerWidth<981){P.forEach(function(k){c.style.removeProperty(k);});return;}
var pr=ph.getBoundingClientRect(),ir=im.getBoundingClientRect(),nw=im.naturalWidth||1672,nh=im.naturalHeight||941,s=Math.max(ir.width/nw,ir.height/nh),dw=nw*s,dh=nh*s,op=getComputedStyle(im).objectPosition.split(' '),ox=parseFloat(op[0])/100,oy=parseFloat(op[1])/100;
if(isNaN(ox))ox=.5;if(isNaN(oy))oy=.5;
var x=ir.left-pr.left+(ir.width-dw)*ox+dw*PX,y=ir.top-pr.top+(ir.height-dh)*oy+dh*PY,cw=c.offsetWidth,ch=c.offsetHeight,fw=document.querySelector('.hero7-features-wrap'),fh=fw?fw.offsetHeight:0;
var l=Math.max(16,Math.min(x,pr.width-cw-16)),t=Math.max(16,Math.min(y-ch/2,pr.height-fh-ch-16));
c.style.setProperty('left',l+'px','important');c.style.setProperty('top',t+'px','important');c.style.setProperty('right','auto','important');c.style.setProperty('bottom','auto','important');}
pos();addEventListener('resize',pos);addEventListener('load',pos);if(!im.complete)im.addEventListener('load',pos);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(pos);})();</script>
