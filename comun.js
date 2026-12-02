/* Utilidades compartidas. Solo ES5: corre en el Safari de iOS 9. */

/* Actualización automática: el iPad guarda los juegos para usarlos sin internet
   (AppCache). Cuando hay una versión nueva la descarga en segundo plano; en cuanto
   termina, la activa y recarga la página para que no se quede con la vieja. */
(function () {
  var ac = window.applicationCache;
  if (!ac) return;
  function listo() { try { ac.swapCache(); } catch (e) {} window.location.reload(); }
  ac.addEventListener('updateready', listo, false);
  if (ac.status === ac.UPDATEREADY) listo();
  // al volver a la app (estaba en segundo plano) revisa si hay cambios
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) { try { ac.update(); } catch (e) {} }
  }, false);
})();

var J = (function () {
  'use strict';
  var Ctx = window.AudioContext || window.webkitAudioContext;
  var audio = null;
  var sonidoOn = true;
  try { sonidoOn = localStorage.getItem('abuela-sonido') !== 'no'; } catch (e) {}

  function desbloquear() {
    if (audio || !Ctx) return;
    try {
      audio = new Ctx();
      var b = audio.createBuffer(1, 1, 22050);
      var s = audio.createBufferSource();
      s.buffer = b; s.connect(audio.destination); s.start(0);
    } catch (e) { audio = null; }
  }
  document.addEventListener('touchstart', desbloquear, false);
  document.addEventListener('mousedown', desbloquear, false);

  function tono(frec, dur, tipo) {
    if (!sonidoOn || !audio) return;
    try {
      var t = audio.currentTime;
      var o = audio.createOscillator();
      var g = audio.createGain();
      o.type = tipo || 'sine';
      o.frequency.setValueAtTime(frec, t);
      g.gain.setValueAtTime(0.16, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + (dur || 0.18));
      o.connect(g); g.connect(audio.destination);
      o.start(t); o.stop(t + (dur || 0.18) + 0.02);
    } catch (e) {}
  }

  function guardar(clave, obj) { try { localStorage.setItem(clave, JSON.stringify(obj)); } catch (e) {} }
  function cargar(clave) { try { return JSON.parse(localStorage.getItem(clave)); } catch (e) { return null; } }
  function borrar(clave) { try { localStorage.removeItem(clave); } catch (e) {} }

  function $(id) { return document.getElementById(id); }

  /* botones: [{texto, accion, claro}] */
  /* Dibujos propios (img/*.png) en lugar de emojis. */
  function img(nombre) { return 'img/' + nombre + '.png'; }
  function dibujo(nombre, clase) { return '<img class="' + (clase || 'dibujo') + '" src="img/' + nombre + '.png" alt="">'; }

  /* Lluvia de papelitos al ganar (ligera: 28 piezas que se borran solas). */
  var COLORES_CONFETI = ['#d8573a', '#f2c14e', '#7fb069', '#5b98da', '#ec8fa8', '#9b7bc8'];
  function confeti() {
    var w = ancho();
    for (var i = 0; i < 28; i++) {
      var c = document.createElement('div');
      c.className = 'confeti';
      c.style.left = Math.floor(Math.random() * w) + 'px';
      c.style.background = COLORES_CONFETI[i % COLORES_CONFETI.length];
      c.style.webkitAnimationDelay = c.style.animationDelay = (Math.random() * 0.8).toFixed(2) + 's';
      document.body.appendChild(c);
      (function (el) { setTimeout(function () { if (el.parentNode) el.parentNode.removeChild(el); }, 3400); })(c);
    }
  }

  /* El título puede traer un emoji viejo: se cambia por un dibujo grande arriba de la ventana. */
  var DIB_TITULO = { '🎉': 'trofeo', '💥': 'bomba', '🌸': 'flor', '🎶': 'nota' };
  function dialogo(titulo, texto, botones, dib) {
    var capa = $('capa');
    var gano = false;
    for (var e in DIB_TITULO) {
      if (titulo.indexOf(e) >= 0) { titulo = titulo.replace(e, ''); if (!dib) dib = DIB_TITULO[e]; if (DIB_TITULO[e] === 'trofeo') gano = true; }
    }
    titulo = titulo.replace(/\s+$/, '');
    var viejo = $('caja').querySelector('.dib');
    if (viejo) viejo.parentNode.removeChild(viejo);
    if (dib) {
      var im = document.createElement('img');
      im.className = 'dib'; im.src = img(dib); im.alt = '';
      $('caja').insertBefore(im, $('caja').firstChild);
    }
    $('caja').style.marginTop = dib ? '-150px' : '-190px';
    if (gano) { confeti(); fanfarria(); }
    $('ctitulo').innerHTML = titulo;
    $('ctexto').innerHTML = texto;
    var zona = $('cbotones');
    zona.innerHTML = '';
    for (var i = 0; i < botones.length; i++) {
      (function (b) {
        var el = document.createElement('button');
        el.className = 'btn' + (b.claro ? ' claro' : '') + (b.clase ? ' ' + b.clase : '');
        el.innerHTML = b.texto;
        el.onclick = function () { capa.style.display = 'none'; if (b.accion) b.accion(); };
        zona.appendChild(el);
      })(botones[i]);
    }
    capa.style.display = 'block';
  }

  var avisoTimer = null;
  function aviso(txt) {
    var a = $('aviso');
    a.innerHTML = txt;
    a.className = 'ver';
    clearTimeout(avisoTimer);
    avisoTimer = setTimeout(function () { a.className = ''; }, 1000);
  }

  function barajar(arr) {
    for (var i = arr.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
    return arr;
  }

  function iniciarBarra(alSalir) {
    var v = $('volver');
    if (v) {
      v.className = 'btn';
      v.innerHTML = '<img src="img/ui-inicio.png" alt="">Inicio';
      v.onclick = function () { if (alSalir) alSalir(); window.location.href = 'index.html'; };
    }
    var s = $('sonido');
    if (s) {
      var pintar = function () {
        s.className = sonidoOn ? 'btn' : 'btn mudo';
        s.innerHTML = '<img src="img/' + (sonidoOn ? 'ui-sonido' : 'ui-mudo') + '.png" alt="Sonido">';
      };
      pintar();
      s.onclick = function () {
        desbloquear();
        sonidoOn = !sonidoOn;
        try { localStorage.setItem('abuela-sonido', sonidoOn ? 'si' : 'no'); } catch (e) {}
        pintar();
      };
    }
    document.addEventListener('touchmove', function (e) { e.preventDefault(); }, false);
  }

  /* En iOS 9 (sobre todo en modo app) el tamaño de pantalla a veces llega mal al abrir
     o al girar, y no siempre avisa. Por eso además de escuchar los eventos se revisa
     el tamaño cada medio segundo y se vuelve a acomodar si cambió. */
  function ancho() { return window.innerWidth || document.documentElement.clientWidth || 1024; }
  function alto() { return window.innerHeight || document.documentElement.clientHeight || 768; }
  function alRedimensionar(fn) {
    var t = null, w = ancho(), h = alto();
    function ya() { clearTimeout(t); t = setTimeout(function () { w = ancho(); h = alto(); fn(); }, 150); }
    // al terminar de cargar solo se reacomoda si el tamaño cambió (si no, cortaría las animaciones de entrada)
    function siCambio() { if (ancho() !== w || alto() !== h) ya(); }
    window.addEventListener('resize', ya, false);
    window.addEventListener('orientationchange', ya, false);
    window.addEventListener('load', siCambio, false);
    setInterval(function () { if (ancho() !== w || alto() !== h) ya(); }, 500);
  }

  function mover(el, x, y) {
    el.style.webkitTransform = 'translate3d(' + x + 'px,' + y + 'px,0)';
    el.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
  }

  /* Llama fn(x, y, objetivo) al tocar (o al hacer clic con el ratón). */
  function toque(el, fn) {
    el.addEventListener('touchstart', function (e) { e.preventDefault(); var t = e.changedTouches[0]; fn(t.clientX, t.clientY, e.target); }, false);
    el.addEventListener('mousedown', function (e) { fn(e.clientX, e.clientY, e.target); }, false);
  }
  /* Busca hacia arriba el elemento que tenga la propiedad indicada. */
  function subir(t, prop, tope) {
    while (t && t !== tope && t[prop] === undefined) t = t.parentNode;
    return t && t[prop] !== undefined ? t : null;
  }
  function azar(n) { return Math.floor(Math.random() * n); }
  function uno(arr) { return arr[azar(arr.length)]; }
  /* Fotos de la familia que se subieron en el Memorama. */
  function fotos() { return cargar('abuela-fotos-v1') || []; }
  var ultFanfarria = 0;
  function fanfarria() {
    var ahora = new Date().getTime();
    if (ahora - ultFanfarria < 1500) return;   // el juego y la ventana de «ganaste» no la tocan dos veces
    ultFanfarria = ahora;
    tono(660, 0.2); setTimeout(function () { tono(880, 0.3); }, 150); setTimeout(function () { tono(1100, 0.35); }, 320); }
  function triste() { tono(300, 0.25); setTimeout(function () { tono(220, 0.3); }, 160); }

  /* ---------- Niveles de dificultad: Fácil · Normal · Difícil ----------
     J.dificultad('gato', function (nivel) { ... }, { facil: 'texto', normal: 'texto', dificil: 'texto' })
     - nivel llega como 'facil', 'normal' o 'dificil'. Normal = como el juego era antes.
     - La primera vez pregunta; después recuerda la elección (abuela-dif-<juego>) y llama
       alElegir de inmediato. En la barra queda un botón para cambiarlo cuando quiera.
     - alElegir se vuelve a llamar cada vez que se cambia el nivel (el juego empieza de nuevo). */
  var NIVELES = ['facil', 'normal', 'dificil'];
  var NOMBRE_NIVEL = { facil: 'F&aacute;cil', normal: 'Normal', dificil: 'Dif&iacute;cil' };
  function nivelGuardado(juego) {
    var n = null;
    try { n = localStorage.getItem('abuela-dif-' + juego); } catch (e) {}
    return NIVELES.indexOf(n) >= 0 ? n : null;
  }
  function barritas(nivel) {
    var cuantas = NIVELES.indexOf(nivel) + 1, h = '<span class="barritas b' + cuantas + '">';
    for (var i = 1; i <= 3; i++) h += '<i class="' + (i <= cuantas ? 'llena' : '') + '" style="height:' + (6 + i * 5) + 'px"></i>';
    return h + '</span>';
  }
  function dificultad(juego, alElegir, textos) {
    textos = textos || {};
    var actual = nivelGuardado(juego);
    var boton = $('nivel');
    if (!boton && $('barra')) {
      boton = document.createElement('button');
      boton.id = 'nivel';
      $('barra').appendChild(boton);
    }
    function pintarBoton() {
      if (!boton) return;
      boton.className = 'btn claro chico' + (actual ? '' : ' oculto');
      boton.innerHTML = actual ? barritas(actual) + NOMBRE_NIVEL[actual] : '';
    }
    function elegir(n) {
      var cambio = n !== actual;
      actual = n;
      try { localStorage.setItem('abuela-dif-' + juego, n); } catch (e) {}
      pintarBoton();
      if (boton && cambio) {   // el botón de la barra brinca y sus barritas se vuelven a llenar
        boton.className += ' recien';
        setTimeout(function () { boton.className = boton.className.replace(' recien', ''); }, 1400);
      }
      if (cambio || !yaEmpezo) { yaEmpezo = true; alElegir(n); }
    }
    var yaEmpezo = false;
    function preguntar(cambiando) {
      var bs = [];
      for (var i = 0; i < 3; i++) {
        (function (n) {
          bs.push({
            texto: barritas(n) + '<b>' + NOMBRE_NIVEL[n] + '</b>' + (textos[n] ? '<small>' + textos[n] + '</small>' : ''),
            clase: 'nivel n-' + n + (n === actual ? ' actual' : ''),
            accion: function () { elegir(n); }
          });
        })(NIVELES[i]);
      }
      if (cambiando) bs.push({ texto: 'Seguir igual', claro: true });
      dialogo('&iquest;Qu&eacute; tan dif&iacute;cil?', cambiando ? 'Si cambias el nivel, el juego empieza de nuevo.' : 'Lo puedes cambiar cuando quieras con el bot&oacute;n de arriba.', bs);
      // esta ventana es más alta que las demás: se centra según lo que mide de verdad
      var caja = $('caja');
      caja.style.marginTop = -Math.min(Math.round(caja.offsetHeight / 2), Math.round(alto() / 2) - 10) + 'px';
    }
    if (boton) boton.onclick = function () { preguntar(true); };
    pintarBoton();
    if (actual) { yaEmpezo = true; alElegir(actual); }
    else preguntar(false);
    return { nivel: function () { return actual; } };
  }

  /* ---------- Animaciones (clases .a-* de comun.css) ----------
     J.animar(el, 'rebote' | 'aparece' | 'salto' | 'sacude' | 'latido' | 'voltea1' | 'voltea2' |
              'entra' | 'sube' | 'encoge' | 'gira', alTerminar, retrasoMs)
     - Pone la clase a-<nombre>; al terminar la quita y llama alTerminar.
     - 'latido' no termina: se quita con J.parar(el).
     - Si el juego vuelve a escribir el className del elemento, puede sumarle J.anim(el)
       para no cortar la animación a medias. */
  var DUR_ANIM = { rebote: 500, aparece: 420, salto: 600, sacude: 450, voltea1: 200, voltea2: 260, entra: 550, sube: 400, encoge: 350, gira: 700 };
  function quitarAnim(el) {
    if (!el || !el._anim) return;
    el.className = (' ' + el.className + ' ').replace(' ' + el._anim + ' ', ' ').replace(/^\s+|\s+$/g, '');
    el.style.webkitAnimationDelay = el.style.animationDelay = '';
    el._anim = '';
  }
  function animar(el, nombre, alTerminar, retraso) {
    if (!el) return;
    quitarAnim(el);
    clearTimeout(el._animT);
    var clase = 'a-' + nombre, ms = DUR_ANIM[nombre];
    el.offsetWidth;   // obliga a reiniciar la animación si ya tenía la misma
    el.style.webkitAnimationDelay = el.style.animationDelay = retraso ? (retraso / 1000) + 's' : '';
    el.className += ' ' + clase;
    el._anim = clase;
    if (!ms) return;   // latido: sigue hasta J.parar
    el._animT = setTimeout(function () {
      if (el._anim === clase) quitarAnim(el);
      if (alTerminar) alTerminar();
    }, ms + (retraso || 0) + 30);
  }
  function parar(el) { if (el) { clearTimeout(el._animT); quitarAnim(el); } }
  function anim(el) { return el && el._anim ? ' ' + el._anim : ''; }

  /* Voltear en 3D: se pone de canto, cambia (cambiar() pone la cara nueva) y regresa. */
  function voltear(el, cambiar, retraso) {
    var hacer = function () {
      animar(el, 'voltea1', function () {
        if (cambiar) cambiar();
        animar(el, 'voltea2');
      });
    };
    if (retraso) setTimeout(hacer, retraso); else hacer();
  }

  /* Uno tras otro: J.escalonar(lista, 'sube', 40) */
  function escalonar(lista, nombre, paso, inicio) {
    for (var i = 0; i < lista.length; i++) animar(lista[i], nombre, null, (inicio || 0) + i * (paso || 40));
  }

  /* Vuela desde (dx, dy) píxeles de distancia hasta donde ya está (para repartir o mover cartas).
     Usa transition sobre transform; al llegar se limpia. */
  function volarDesde(el, dx, dy, retraso, dur, giro, alLlegar) {
    if (!el) return;
    dur = dur || 450;
    var ini = 'translate3d(' + dx + 'px,' + dy + 'px,0) rotate(' + (giro || 0) + 'deg)';
    el.style.webkitTransition = el.style.transition = 'none';
    el.style.webkitTransform = el.style.transform = ini;
    el.offsetWidth;
    var t = '-webkit-transform ' + dur + 'ms cubic-bezier(0.2, 0.8, 0.3, 1.08) ' + (retraso || 0) + 'ms';
    el.style.webkitTransition = t;
    el.style.transition = t.replace('-webkit-transform', 'transform');
    el.style.webkitTransform = el.style.transform = 'translate3d(0,0,0)';
    setTimeout(function () {
      el.style.webkitTransition = el.style.transition = '';
      el.style.webkitTransform = el.style.transform = '';
      if (alLlegar) alLlegar();
    }, dur + (retraso || 0) + 40);
  }

  /* Texto que flota hacia arriba en (x, y) de la pantalla: J.puntos('+10', x, y) */
  function puntos(texto, x, y, color) {
    var d = document.createElement('div');
    d.className = 'jflota';
    d.innerHTML = texto;
    d.style.left = Math.round(x) + 'px'; d.style.top = Math.round(y - 20) + 'px';
    if (color) d.style.color = color;
    document.body.appendChild(d);
    setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 1200);
  }

  /* Chispitas que salen disparadas desde (x, y). Pocas, para que el iPad 2 no sufra. */
  function chispas(x, y, cuantas, colores) {
    cuantas = cuantas || 10;
    colores = colores || COLORES_CONFETI;
    var lista = [];
    for (var i = 0; i < cuantas; i++) {
      var c = document.createElement('div');
      var esEstrella = i % 3 === 0;
      c.className = 'jchispa' + (esEstrella ? ' estrella' : '');
      if (esEstrella) c.innerHTML = '<img class="dibujo" src="img/estrella.png" alt="">';
      else c.style.background = colores[i % colores.length];
      c.style.left = Math.round(x) + 'px'; c.style.top = Math.round(y) + 'px';
      document.body.appendChild(c);
      lista.push(c);
    }
    document.body.offsetWidth;
    for (i = 0; i < lista.length; i++) {
      var ang = (i / lista.length) * Math.PI * 2 + Math.random() * 0.5, dist = 50 + Math.random() * 60;
      var tr = 'translate3d(' + Math.round(Math.cos(ang) * dist) + 'px,' + Math.round(Math.sin(ang) * dist) + 'px,0) scale(0.3) rotate(' + azar(180) + 'deg)';
      lista[i].style.webkitTransform = lista[i].style.transform = tr;
      lista[i].style.opacity = '0';
    }
    setTimeout(function () { for (var k = 0; k < lista.length; k++) if (lista[k].parentNode) lista[k].parentNode.removeChild(lista[k]); }, 700);
  }
  /* Centro de un elemento en la pantalla, para lanzar puntos o chispas desde ahí. */
  function centro(el) {
    var r = el.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }

  return {
    animar: animar, parar: parar, anim: anim, voltear: voltear, escalonar: escalonar, volarDesde: volarDesde,
    puntos: puntos, chispas: chispas, centro: centro,
    dificultad: dificultad, nivel: nivelGuardado,
    img: img, dibujo: dibujo, confeti: confeti, sonido: function () { return sonidoOn; },
    toque: toque, subir: subir, azar: azar, uno: uno, fotos: fotos, fanfarria: fanfarria, triste: triste,
    tono: tono, guardar: guardar, cargar: cargar, borrar: borrar, $: $,
    dialogo: dialogo, aviso: aviso, barajar: barajar, iniciarBarra: iniciarBarra,
    alRedimensionar: alRedimensionar, mover: mover, ancho: ancho, alto: alto
  };
})();
