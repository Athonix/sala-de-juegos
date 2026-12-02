/* Utilidades compartidas. Solo ES5: corre en el Safari de iOS 9. */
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

  function alRedimensionar(fn) {
    var t = null;
    window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fn, 150); }, false);
  }

  function mover(el, x, y) {
    el.style.webkitTransform = 'translate3d(' + x + 'px,' + y + 'px,0)';
    el.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
  }

  return {
    tono: tono, guardar: guardar, cargar: cargar, borrar: borrar, $: $,
    dialogo: dialogo, aviso: aviso, barajar: barajar, iniciarBarra: iniciarBarra,
    alRedimensionar: alRedimensionar, mover: mover
  };
})();
