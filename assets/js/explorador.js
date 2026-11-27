/* Explorador de etimologías · datos: assets/datos/lexico.json (extraídos del libro) */
(function(){
  'use strict';
  var raiz=document.documentElement.getAttribute('data-raiz')||'';
  var $=function(s,c){return (c||document).querySelector(s)};
  var caja=$('#explorador'); if(!caja) return;
  var q=$('#ex-q'), lista=$('#ex-lista'), ficha=$('#ex-ficha'), cuenta=$('#ex-cuenta'), selCap=$('#ex-cap'), arboles=$('#ex-arboles'), chips=$('#ex-lenguas');
  var D=null, lengua='todas', actual=null;

  var LENG={lat:{n:'Latín',c:'lat'},gr:{n:'Griego',c:'gr'},ar:{n:'Árabe',c:'ar'},otras:{n:'Otras lenguas y formaciones',c:'ie'}};
  function quitar(s){return (s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase()}
  function texto(h){var d=document.createElement('div');d.innerHTML=h;return d.textContent}
  function lenguaDe(t){var e=texto(t.e).trim().toLowerCase();
    if(/^(lat|del lat|bajo lat)/.test(e)) return 'lat';
    if(/^(gr|del gr)/.test(e)) return 'gr';
    if(/^(ár|ar\.|del ár|del ar)/.test(e)||/\bár\./.test(e)) return 'ar';
    return 'otras'}
  function etimo(t){var m=/<i>([^<]+)<\/i>/.exec(t.e);return m?quitar(m[1]).replace(/[^a-zα-ωāēīōūŷṣḥ\- ]/g,'').trim():''}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  fetch(raiz+'assets/datos/lexico.json').then(function(r){return r.json()}).then(function(d){
    D=d;
    D.terminos.forEach(function(t,i){t.i=i;t.l=lenguaDe(t);var e=texto(t.e).toLowerCase();t.ls={lat:/\blat\./.test(e)||t.l==='lat',gr:/\bgr\./.test(e)||t.l==='gr',ar:/ár\.|al-juw/.test(e),otras:t.l==='otras'};t.b=t.k+' '+quitar(texto(t.e));t.et=etimo(t)});
    D.terminos.sort(function(a,b){return a.k.localeCompare(b.k,'es')});
    D.porClave={};D.terminos.forEach(function(t){(D.porClave[t.k]=D.porClave[t.k]||[]).push(t)});
    Object.keys(D.capitulos).forEach(function(n){var o=document.createElement('option');o.value=n;o.textContent=n+'. '+D.capitulos[n];selCap.appendChild(o)});
    var cont={todas:D.terminos.length,lat:0,gr:0,ar:0,otras:0};D.terminos.forEach(function(t){for(var k in t.ls)if(t.ls[k])cont[k]++});
    chips.innerHTML=['todas','lat','gr','ar','otras'].map(function(k){return '<button type="button" class="chip'+(k==='todas'?' on':'')+'" data-l="'+k+'" aria-pressed="'+(k==='todas')+'">'+(k==='todas'?'Todas':LENG[k].n.split(' ')[0])+' <small>'+cont[k]+'</small></button>'}).join('');
    caja.classList.add('listo');
    leerHash(); filtrar(); pintarArboles();
  }).catch(function(){lista.innerHTML='<p class="aviso">No se ha podido cargar el léxico. Vuelve a intentarlo en un momento.</p>'});

  function filtrar(){
    var s=quitar(q.value.trim()), cap=selCap.value, res=D.terminos.filter(function(t){
      return (lengua==='todas'||t.ls[lengua])&&(!cap||String(t.c)===cap)&&(!s||t.b.indexOf(s)>=0)});
    if(s) res.sort(function(a,b){var pa=a.k.indexOf(s)===0?0:(a.k.indexOf(s)>0?1:2),pb=b.k.indexOf(s)===0?0:(b.k.indexOf(s)>0?1:2);return pa-pb||a.k.localeCompare(b.k,'es')});
    cuenta.textContent=res.length===1?'1 término':res.length+' términos';
    lista.innerHTML=res.slice(0,400).map(function(t){return '<li><button type="button" data-i="'+t.i+'"'+(actual&&actual.i===t.i?' aria-current="true"':'')+'><b>'+esc(t.t)+'</b><span class="'+LENG[t.l].c+'">'+texto(t.e).slice(0,60)+'</span></button></li>'}).join('')+(res.length>400?'<li class="mas-res">Escribe algo más para afinar la búsqueda…</li>':'')+(res.length?'':'<li class="mas-res">Ninguna palabra coincide. Prueba con otra o quita los filtros.</li>');
    if(!actual&&res.length) mostrar(res[0],false);
    pintarArboles();
  }

  function mostrar(t,mover){
    actual=t;
    var mismas=t.et?D.terminos.filter(function(o){return o!==t&&o.et&&o.et===t.et}).slice(0,12):[];
    var delCap=D.terminos.filter(function(o){return o!==t&&o.c===t.c}).slice(0,0);
    var w=t.k, ra=D.raices.filter(function(r){return r.ramas.some(function(b){return b.p.some(function(p){return quitar(p).replace(/\s*\(.*\)/,'')===w})})});
    var capHref=t.c===7?raiz+'muestra/':raiz+'libro/#capitulos';
    ficha.innerHTML='<p class="eyebrow">'+(t.ls.ar&&t.l!=='ar'?LENG[t.l].n+' · herencia árabe':LENG[t.l].n)+'</p><h2 class="voz-ex">'+esc(t.t)+'</h2>'+
      '<p class="etim '+LENG[t.l].c+'">'+t.e+'</p><p class="def">'+t.d+'</p>'+
      '<a class="cap-ref" href="'+capHref+'"><span>Capítulo '+t.c+'</span>'+esc(D.capitulos[t.c]||'')+(t.c===7?' · <em>léelo gratis</em>':'')+'</a>'+
      (ra.length?'<div class="ex-bloque"><h3>Su raíz</h3>'+ra.map(arbol).join('')+'</div>':'')+
      (mismas.length?'<div class="ex-bloque"><h3>Del mismo étimo</h3><p class="rel">'+mismas.map(function(o){return '<button type="button" data-i="'+o.i+'">'+esc(o.t)+'</button>'}).join('')+'</p></div>':'')+
      '<p class="compartir"><a href="#t='+encodeURIComponent(t.t)+'">Enlace a esta palabra</a></p>';
    [].forEach.call(lista.querySelectorAll('button[aria-current]'),function(b){b.removeAttribute('aria-current')});
    var b=lista.querySelector('button[data-i="'+t.i+'"]'); if(b) b.setAttribute('aria-current','true');
    if(mover&&innerWidth<980) ficha.scrollIntoView({behavior:'smooth',block:'start'});
    ficha.classList.remove('entra');void ficha.offsetWidth;ficha.classList.add('entra');
  }

  function arbol(r){
    return '<article class="arbol"><p class="ar-raiz">'+esc(r.r)+'</p><p class="ar-sig">‘'+esc(r.s)+'’</p><div class="ar-ramas">'+
      r.ramas.map(function(b){return '<div class="rama"><p class="ar-et">'+b.r+'</p><p class="ar-pal">'+b.p.map(function(p){var k=quitar(p).replace(/\s*\(.*\)/,'');return D.porClave[k]?'<button type="button" data-k="'+esc(k)+'">'+esc(p)+'</button>':'<span>'+esc(p)+'</span>'}).join('')+'</p></div>'}).join('')+
      '</div><p class="ar-cap">Capítulo '+r.c+' · '+esc(D.capitulos[r.c]||'')+'</p></article>';
  }

  function pintarArboles(){
    if(!D) return;
    var s=quitar(q.value.trim()), cap=selCap.value;
    var rs=D.raices.filter(function(r){return (!cap||String(r.c)===cap)&&(!s||quitar(r.r+' '+r.s+' '+r.ramas.map(function(b){return texto(b.r)+' '+b.p.join(' ')}).join(' ')).indexOf(s)>=0)});
    $('#ex-cuenta-r').textContent=rs.length===1?'1 raíz':rs.length+' raíces';
    arboles.innerHTML=rs.map(arbol).join('')||'<p class="mas-res">Ninguna raíz coincide con la búsqueda.</p>';
  }

  function porIndice(i){for(var k=0;k<D.terminos.length;k++)if(D.terminos[k].i===i)return D.terminos[k]}
  document.addEventListener('click',function(e){
    var b=e.target.closest('#explorador button[data-i]'); if(b){mostrar(porIndice(+b.getAttribute('data-i')),true);return}
    var k=e.target.closest('#explorador button[data-k]'); if(k){var t=D.porClave[k.getAttribute('data-k')][0];mostrar(t,false);ficha.scrollIntoView({behavior:'smooth',block:'start'});return}
    var c=e.target.closest('#ex-lenguas .chip'); if(c){lengua=c.getAttribute('data-l');[].forEach.call(chips.children,function(x){x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});actual=null;filtrar()}
  });
  var tmr; q.addEventListener('input',function(){clearTimeout(tmr);tmr=setTimeout(function(){actual=null;filtrar()},120)});
  selCap.addEventListener('change',function(){actual=null;filtrar()});
  $('#ex-azar').addEventListener('click',function(){if(!D)return;q.value='';selCap.value='';lengua='todas';[].forEach.call(chips.children,function(x){x.classList.toggle('on',x.getAttribute('data-l')==='todas')});var t=D.terminos[Math.floor(Math.random()*D.terminos.length)];actual=t;filtrar();mostrar(t,true)});
  function leerHash(){var m=/[#&]t=([^&]+)/.exec(location.hash);if(m&&D){var k=quitar(decodeURIComponent(m[1]));if(D.porClave[k]){actual=D.porClave[k][0];filtrar();mostrar(actual,false)}}
    var qs=new URLSearchParams(location.search).get('q');
    if(qs&&D&&!m){var kq=quitar(qs.trim());if(D.porClave[kq]){actual=D.porClave[kq][0];filtrar();mostrar(actual,false)}else{q.value=qs;actual=null;filtrar()}}}
  addEventListener('hashchange',leerHash);
})();
