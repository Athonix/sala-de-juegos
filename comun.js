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
  function dialogo(titulo, texto, botones) {
    var capa = $('capa');
    $('ctitulo').innerHTML = titulo;
    $('ctexto').innerHTML = texto;
    var zona = $('cbotones');
    zona.innerHTML = '';
    for (var i = 0; i < botones.length; i++) {
      (function (b) {
        var el = document.createElement('button');
        el.className = 'btn' + (b.claro ? ' claro' : '');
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
    a.style.opacity = '1';
    clearTimeout(avisoTimer);
    avisoTimer = setTimeout(function () { a.style.opacity = '0'; }, 1000);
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
    if (v) v.onclick = function () { if (alSalir) alSalir(); window.location.href = 'index.html'; };
    var s = $('sonido');
    if (s) {
      var pintar = function () { s.innerHTML = sonidoOn ? '🔊' : '🔇'; };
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
    window.addEventListener('resize', ya, false);
    window.addEventListener('orientationchange', ya, false);
    window.addEventListener('load', ya, false);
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
  function fanfarria() { tono(660, 0.2); setTimeout(function () { tono(880, 0.3); }, 150); setTimeout(function () { tono(1100, 0.35); }, 320); }
  function triste() { tono(300, 0.25); setTimeout(function () { tono(220, 0.3); }, 160); }

  return {
    toque: toque, subir: subir, azar: azar, uno: uno, fotos: fotos, fanfarria: fanfarria, triste: triste,
    tono: tono, guardar: guardar, cargar: cargar, borrar: borrar, $: $,
    dialogo: dialogo, aviso: aviso, barajar: barajar, iniciarBarra: iniciarBarra,
    alRedimensionar: alRedimensionar, mover: mover, ancho: ancho, alto: alto
  };
})();
