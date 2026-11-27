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

  /* Año en el pie */
  $$('[data-anio]').forEach(function(el){el.textContent=new Date().getFullYear()});
})();
