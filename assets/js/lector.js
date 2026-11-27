/* Lector del capítulo de muestra: doble página, navegación, miniaturas, índice y ampliación */
(function(){
  'use strict';
  var L=document.getElementById('lector'); if(!L) return;
  var N=+L.getAttribute('data-paginas'), base=L.getAttribute('data-base');
  var esc=L.querySelector('.lt-escena'), num=L.querySelector('.lt-num'), prev=L.querySelector('.lt-prev'), next=L.querySelector('.lt-next');
  var minis=L.querySelector('.lt-minis'), zoom=document.getElementById('lt-zoom'), zimg=zoom.querySelector('img');
  var doble=function(){return innerWidth>=900 && L.getAttribute('data-vista')!=='una'};
  var p=1;

  function pliego(n){ // páginas visibles para la página n
    if(!doble()) return [n];
    if(n===1) return [1];
    var izq=n%2===0?n:n-1; return izq+1<=N?[izq,izq+1]:[izq];
  }
  function img(n){return '<button type="button" class="lt-hoja" data-n="'+n+'" aria-label="Ampliar la página '+n+'"><img src="'+base+'p'+(n<10?'0':'')+n+'.webp" width="1075" height="1521" alt="Página '+n+' del capítulo 7" decoding="async"></button>'}
  function ir(n,anim){
    n=Math.max(1,Math.min(N,n)); var vis=pliego(n), dir=n>p?1:-1; p=vis[0];
    esc.classList.toggle('sola',vis.length===1);esc.classList.toggle('primera',vis[0]===1&&doble());
    esc.innerHTML=vis.map(img).join('');
    if(anim){esc.classList.remove('va','viene');void esc.offsetWidth;esc.classList.add(dir>0?'va':'viene')}
    num.textContent=(vis.length>1?'Páginas '+vis[0]+'–'+vis[1]:'Página '+vis[0])+' de '+N;
    prev.disabled=vis[0]<=1; next.disabled=vis[vis.length-1]>=N;
    [].forEach.call(minis.children,function(b){var k=+b.getAttribute('data-n');b.classList.toggle('on',vis.indexOf(k)>=0);if(k===vis[0]&&anim)b.scrollIntoView({block:'nearest',inline:'center',behavior:'smooth'})});
    [].forEach.call(L.querySelectorAll('.lt-indice [data-n]'),function(a){var k=+a.getAttribute('data-n'),h=+a.getAttribute('data-hasta');a.classList.toggle('on',vis.some(function(v){return v>=k&&v<=h}))});
    history.replaceState(null,'','#p='+vis[0]);
    // precarga
    [vis[vis.length-1]+1,vis[vis.length-1]+2,vis[0]-1].forEach(function(k){if(k>=1&&k<=N){var im=new Image();im.src=base+'p'+(k<10?'0':'')+k+'.webp'}});
  }
  function paso(d){var vis=pliego(p);ir(d>0?vis[vis.length-1]+1:(doble()&&vis[0]>1?vis[0]-1:vis[0]-1),true)}

  var t='';for(var i=1;i<=N;i++)t+='<button type="button" data-n="'+i+'" aria-label="Ir a la página '+i+'"><img src="'+base+'t'+(i<10?'0':'')+i+'.webp" alt="" loading="lazy" width="180" height="255"><span>'+i+'</span></button>';
  minis.innerHTML=t;
  minis.addEventListener('click',function(e){var b=e.target.closest('[data-n]');if(b)ir(+b.getAttribute('data-n'),true)});
  L.querySelector('.lt-indice').addEventListener('click',function(e){var a=e.target.closest('[data-n]');if(a){e.preventDefault();ir(+a.getAttribute('data-n'),true);L.scrollIntoView({behavior:'smooth',block:'start'})}});
  prev.addEventListener('click',function(){paso(-1)}); next.addEventListener('click',function(){paso(1)});
  L.querySelector('.lt-vista').addEventListener('click',function(){var una=L.getAttribute('data-vista')!=='una';L.setAttribute('data-vista',una?'una':'doble');this.textContent=una?'Doble página':'Una página';ir(p,false)});
  document.addEventListener('keydown',function(e){
    if(!zoom.hidden){if(e.key==='Escape')cerrar();return}
    if(/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))return;
    if(e.key==='ArrowRight'){paso(1)} if(e.key==='ArrowLeft'){paso(-1)}});
  var x0=null; esc.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
  esc.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>50)paso(dx<0?1:-1);x0=null});

  /* Ampliación */
  var ult=null;
  esc.addEventListener('click',function(e){var b=e.target.closest('.lt-hoja');if(!b)return;var n=+b.getAttribute('data-n');ult=b;
    zimg.src=base+'z'+(n<10?'0':'')+n+'.webp';zimg.alt='Página '+n+' ampliada';zoom.hidden=false;document.body.style.overflow='hidden';zoom.querySelector('.lt-cerrar').focus()});
  function cerrar(){zoom.hidden=true;document.body.style.overflow='';zimg.removeAttribute('src');if(ult)ult.focus()}
  zoom.querySelector('.lt-cerrar').addEventListener('click',cerrar);
  zoom.addEventListener('click',function(e){if(e.target===zoom)cerrar()});
  zimg.addEventListener('click',function(){zoom.classList.toggle('grande')});

  var m=/#p=(\d+)/.exec(location.hash); ir(m?+m[1]:1,false);
  var rt; addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){ir(p,false)},150)});
})();
