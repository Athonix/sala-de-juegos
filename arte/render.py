# -*- coding: utf-8 -*-
"""Convierte los dibujos SVG a PNG con Chrome sin ventana.

Uso:  python3 arte/render.py hoja     -> arte/hoja.html (para revisar a ojo)
      python3 arte/render.py png      -> img/*.png (160 px) e iconos/*.png (180 px)
"""
import base64
import os
import re
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import dibujos  # noqa: E402
import iconos  # noqa: E402

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def hoja():
    partes = []
    for n in sorted(dibujos.D):
        fondo = '#3d5a36' if n.startswith('ui-') else '#fffaf0'
        partes.append('<figure style="display:inline-block;margin:6px;background:%s;padding:6px;border-radius:10px">'
                      '%s<figcaption style="font:12px sans-serif;text-align:center">%s</figcaption></figure>'
                      % (fondo, dibujos.svg(n, 110), n))
    for n in sorted(iconos.I):
        partes.append('<figure style="display:inline-block;margin:6px">%s'
                      '<figcaption style="font:12px sans-serif;text-align:center">%s</figcaption></figure>'
                      % (iconos.svg(n, 120), n))
    with open(os.path.join(AQUI, 'hoja.html'), 'w') as f:
        f.write('<!DOCTYPE html><meta charset="utf-8"><body style="background:#efe6d6">%s</body>' % ''.join(partes))
    print('hoja.html con %d dibujos y %d íconos' % (len(dibujos.D), len(iconos.I)))


def rasterizar(trabajos):
    """trabajos: [(svg_texto, lado, ruta_png)]. Una sola corrida de Chrome."""
    items = []
    for i, (s, lado, ruta) in enumerate(trabajos):
        uri = 'data:image/svg+xml;base64,' + base64.b64encode(s.encode('utf-8')).decode()
        items.append('{u:"%s",l:%d}' % (uri, lado))
    html = ('<!DOCTYPE html><body><pre id="o"></pre><script>'
            'var L=[%s],o=[],n=0;'
            'L.forEach(function(it,i){var im=new Image();im.onload=function(){'
            'var c=document.createElement("canvas");c.width=it.l;c.height=it.l;'
            'c.getContext("2d").drawImage(im,0,0,it.l,it.l);o[i]=c.toDataURL("image/png");'
            'if(++n===L.length)document.getElementById("o").textContent=o.join("\\n");};im.src=it.u;});'
            '</script></body>' % ','.join(items))
    tmp = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False)
    tmp.write(html)
    tmp.close()
    salida = subprocess.check_output([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=20000',
                                      '--dump-dom', 'file://' + tmp.name], stderr=subprocess.DEVNULL).decode()
    os.unlink(tmp.name)
    pre = re.search(r'<pre id="o">(.*?)</pre>', salida, re.S).group(1).strip().split('\n')
    assert len(pre) == len(trabajos), 'Chrome devolvió %d de %d' % (len(pre), len(trabajos))
    for (s, lado, ruta), d in zip(trabajos, pre):
        with open(ruta, 'wb') as f:
            f.write(base64.b64decode(d.split(',', 1)[1]))


def png():
    os.makedirs(os.path.join(RAIZ, 'img'), exist_ok=True)
    t = [(dibujos.svg(n, 160, 2), 160, os.path.join(RAIZ, 'img', n + '.png')) for n in sorted(dibujos.D)]
    t += [(iconos.svg(n, 180), 180, os.path.join(RAIZ, 'iconos', n + '.png')) for n in sorted(iconos.I)]
    rasterizar(t)
    print('Listo: %d dibujos en img/ y %d íconos en iconos/' % (len(dibujos.D), len(iconos.I)))


if __name__ == '__main__':
    {'hoja': hoja, 'png': png}[sys.argv[1] if len(sys.argv) > 1 else 'hoja']()
