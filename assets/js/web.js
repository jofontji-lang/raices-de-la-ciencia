/* Raíces de la ciencia · comportamiento de la web (sin dependencias) */
(function(){
  'use strict';
  var C = window.RAICES || {enlaces:{},precios:{}};
  var $  = function(s,c){return (c||document).querySelector(s)};
  var $$ = function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};

  /* Menú en móvil */
  var menu=$('#menu'), mb=$('#menu-btn');
  if(menu && mb){
    mb.addEventListener('click',function(){var o=menu.classList.toggle('abierto');mb.setAttribute('aria-expanded',o)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'){menu.classList.remove('abierto');mb.setAttribute('aria-expanded','false')}});
  }

  /* Canales de compra: el botón se activa solo cuando hay enlace en config.js */
  $$('[data-canal]').forEach(function(card){
    var k=card.getAttribute('data-canal'), url=(C.enlaces||{})[k], precio=(C.precios||{})[k];
    var p=$('.precio',card), b=$('.btn',card);
    if(p){
      if(precio){p.classList.remove('sin');p.innerHTML=precio+(url?'':'<small>Precio previsto</small>')}
      else{p.classList.add('sin');p.textContent='Precio por anunciar'}
    }
    if(b){
      if(url){b.href=url;b.removeAttribute('aria-disabled');b.rel='noopener';b.target='_blank';b.innerHTML=b.getAttribute('data-texto')+' <span class="flecha">→</span>'}
      else{b.removeAttribute('href');b.setAttribute('aria-disabled','true');b.textContent='Próximamente'}
    }
  });

  /* Capítulo de muestra */
  $$('[data-muestra]').forEach(function(b){
    if(C.muestra){b.href=b.getAttribute('data-raiz')+C.muestra;b.removeAttribute('aria-disabled');b.innerHTML='Descargar el PDF <span class="flecha">→</span>'}
    else{b.removeAttribute('href');b.setAttribute('aria-disabled','true');b.textContent='Próximamente'}
  });

  /* Correo visible */
  $$('[data-correo]').forEach(function(el){
    if(C.correo){el.innerHTML='<a href="mailto:'+C.correo+'">'+C.correo+'</a>'}
  });

  /* Formulario de contacto: abre el programa de correo del visitante */
  var fc=$('form.contacto');
  if(fc){fc.addEventListener('submit',function(e){
    e.preventDefault();
    var ok=$('.ok-claro',fc);
    if(!C.correo){ok.textContent='El formulario se activará muy pronto. Gracias por la paciencia.';ok.hidden=false;return}
    var asunto='['+fc.motivo.value+'] '+fc.nombre.value;
    var cuerpo=fc.mensaje.value+'\n\n'+fc.nombre.value+' · '+fc.correo.value;
    location.href='mailto:'+C.correo+'?subject='+encodeURIComponent(asunto)+'&body='+encodeURIComponent(cuerpo);
    ok.textContent='Se ha abierto tu programa de correo con el mensaje listo para enviar.';ok.hidden=false;
  })}

  /* Boletín */
  $$('form.suscripcion').forEach(function(f){
    if(C.boletin){f.action=C.boletin;f.method='post';f.target='_blank'}
    f.addEventListener('submit',function(e){
      var ok=f.parentNode.querySelector('.ok');
      if(!C.boletin){e.preventDefault();ok.textContent='El boletín empezará con la publicación del libro. Muy pronto podrás apuntarte aquí.';ok.hidden=false}
    });
  });

  /* Familias de raíces (pestañas) */
  var F={
    ie:{n:'Indoeuropeas',c:'var(--gris)',r:[
      {o:'Indoeuropeo',f:'*dwo-',g:'dos',h:['dos','doble','dúo','dilema']},
      {o:'Indoeuropeo',f:'*ḱm̥tóm',g:'cien',h:['ciento','centímetro','porcentaje','hectárea']},
      {o:'Indoeuropeo',f:'*mendʰ-',g:'aprender',h:['matemática','polimatía']}]},
    la:{n:'Latinas',c:'var(--ladrillo)',r:[
      {o:'Latín',f:'calx',g:'piedra caliza',h:['cálculo','calcular','calculadora']},
      {o:'Latín',f:'frangere',g:'romper',h:['fracción','fractal','infracción']},
      {o:'Latín',f:'tangere',g:'tocar',h:['tangente','contacto','tangible']},
      {o:'Latín',f:'secare',g:'cortar',h:['secante','sección','sector']},
      {o:'Latín',f:'radix',g:'raíz',h:['raíz','radical','erradicar']},
      {o:'Latín',f:'quotiens',g:'cuántas veces',h:['cociente','cuota']}]},
    gr:{n:'Griegas',c:'var(--pizarra)',r:[
      {o:'Griego',f:'γωνία',g:'ángulo',h:['polígono','diagonal','trigonometría']},
      {o:'Griego',f:'ὑποτείνουσα',g:'la que se tiende por debajo',h:['hipotenusa']},
      {o:'Griego',f:'ἰσοσκελής',g:'de piernas iguales',h:['isósceles']},
      {o:'Griego',f:'μέτρον',g:'medida',h:['geometría','perímetro','diámetro','simetría']},
      {o:'Griego',f:'παράλληλος',g:'uno junto al otro',h:['paralelo','paralelogramo']},
      {o:'Griego',f:'μάθημα',g:'lo que se aprende',h:['matemática']}]},
    ar:{n:'Árabes',c:'var(--salvia)',r:[
      {o:'Árabe',f:'al-ŷabr',g:'la reducción',h:['álgebra','algebraico']},
      {o:'Árabe',f:'al-Juārizmī',g:'nombre de un matemático',h:['algoritmo','guarismo']},
      {o:'Árabe',f:'ṣifr',g:'vacío',h:['cifra','cero']}]}
  };
  var tabs=$('#pestanas'), panel=$('#familias');
  if(tabs && panel){
    var keys=Object.keys(F);
    var sel=function(k,foco){
      $$('.pestana',tabs).forEach(function(b){var on=b.id==='tab-'+k;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;if(on&&foco)b.focus()});
      panel.setAttribute('aria-labelledby','tab-'+k);
      panel.innerHTML=F[k].r.map(function(r){
        return '<article class="ficha-raiz" style="--c:'+F[k].c+'"><p class="origen">'+r.o+'</p><p class="forma"'+(k==='gr'?' style="font-family:var(--f-griego)"':'')+'>'+r.f+'</p><p class="glosa">‘'+r.g+'’</p><div class="hijos">'+r.h.map(function(h){return '<span>'+h+'</span>'}).join('')+'</div></article>'}).join('');
    };
    keys.forEach(function(k){
      var b=document.createElement('button');b.type='button';b.className='pestana';b.setAttribute('role','tab');b.id='tab-'+k;
      b.setAttribute('aria-controls','familias');b.style.setProperty('--c',F[k].c);b.innerHTML='<i></i>'+F[k].n;
      b.addEventListener('click',function(){sel(k)});
      b.addEventListener('keydown',function(e){var i=keys.indexOf(k);
        if(e.key==='ArrowRight'){e.preventDefault();sel(keys[(i+1)%keys.length],true)}
        if(e.key==='ArrowLeft'){e.preventDefault();sel(keys[(i+keys.length-1)%keys.length],true)}});
      tabs.appendChild(b);
    });
    sel('la');
  }

  /* ---------------- Movimiento ---------------- */
  var quieto=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Longitud de los trazos que se dibujan solos */
  $$('.dibuja').forEach(function(p){try{p.style.setProperty('--l',Math.ceil(p.getTotalLength()))}catch(e){}});

  /* Aparición al desplazarse */
  var vigilar=$$('.revela, .dibuja-grupo, .cabecera-sec');
  if('IntersectionObserver' in window && !quieto){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visto');io.unobserve(e.target)}})},{rootMargin:'0px 0px -10% 0px',threshold:.06});
    vigilar.forEach(function(el){io.observe(el)});
  } else { vigilar.forEach(function(el){el.classList.add('visto')}) }

  /* Cifras que cuentan */
  $$('[data-cuenta]').forEach(function(el){
    var fin=+el.getAttribute('data-cuenta');
    if(quieto||!('IntersectionObserver' in window)){el.textContent=fin;return}
    el.textContent='0';
    var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();
      var t0=null;var paso=function(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/1600);el.textContent=Math.round(fin*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(paso)};
      requestAnimationFrame(paso)},{threshold:.5});
    o.observe(el);
  });

  /* Paralaje de marcas de agua y panorámicas */
  var capas=$$('[data-vel]');
  if(capas.length && !quieto){
    var pend=false;
    var mover=function(){pend=false;var vh=innerHeight;
      capas.forEach(function(el){var box=el.parentNode.getBoundingClientRect();if(box.bottom<-200||box.top>vh+200)return;
        var c=(box.top+box.height/2-vh/2), v=+el.getAttribute('data-vel'), x=el.getAttribute('data-eje')==='x';
        el.style.transform=x?'translateX(calc(-50% + '+(c*v)+'px))':'translateY('+(c*v)+'px)';});};
    addEventListener('scroll',function(){if(!pend){pend=true;requestAnimationFrame(mover)}},{passive:true});
    addEventListener('resize',mover);mover();
  }

  /* El libro sigue al ratón */
  var esc=$('.heroe .escena'), lib=esc&&$('.libro3d',esc);
  if(lib && !quieto && matchMedia('(pointer:fine)').matches){
    esc.addEventListener('mousemove',function(e){var r=esc.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
      lib.style.transform='perspective(1400px) rotateY('+(-16+x*22)+'deg) rotateX('+(4-y*14)+'deg)'});
    esc.addEventListener('mouseleave',function(){lib.style.transform=''});
  }

  /* Palabras que se suceden en el héroe */
  $$('.rotador').forEach(function(r){
    var sp=$$('span',r), i=0; if(sp.length<2||quieto)return;
    setInterval(function(){var a=sp[i];a.classList.remove('on');a.classList.add('fuera');i=(i+1)%sp.length;var b=sp[i];b.classList.remove('fuera');b.classList.add('on');setTimeout(function(){a.classList.remove('fuera')},800)},2600);
  });

  /* Redes sociales en el pie */
  var NOM={instagram:'Instagram',youtube:'YouTube',tiktok:'TikTok',bluesky:'Bluesky',x:'X'};
  $$('[data-redes]').forEach(function(ul){var R=C.redes||{},h='';
    Object.keys(R).forEach(function(k){if(R[k])h+='<li><a href="'+R[k]+'" rel="me noopener" target="_blank">'+(NOM[k]||k)+'</a></li>'});
    if(h){ul.innerHTML=h}else{ul.hidden=true}});

  /* Año en el pie */
  $$('[data-anio]').forEach(function(el){el.textContent=new Date().getFullYear()});
})();
