# -*- coding: utf-8 -*-
"""Íconos de cada juego (menú y pantalla de inicio del iPad). Cuadro de 100x100."""
from dibujos import D, T, g

F = 'font-family="Avenir Next, Avenir, Helvetica Neue, sans-serif" font-weight="700"'


def d(nombre, x, y, s, rot=0):
    return '<g transform="translate(%s %s) rotate(%s %s %s) scale(%s)">%s</g>' % (x, y, rot, 50 * s, 50 * s, s, D[nombre])


def fondo(c1, c2):
    # color de fondo, un círculo más claro y una sombrita en el piso
    return ('<rect width="100" height="100" fill="%s"/>'
            '<circle cx="50" cy="46" r="40" fill="%s"/>'
            '<g fill="#fff" fill-opacity=".18"><circle cx="12" cy="14" r="3"/><circle cx="88" cy="20" r="2.5"/>'
            '<circle cx="90" cy="84" r="3"/><circle cx="10" cy="82" r="2"/></g>' % (c1, c2))


def sombra(cx=50, cy=88, rx=30):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="4.5" fill="%s" fill-opacity=".16"/>' % (cx, cy, rx, T)


def texto(x, y, t, tam=20, color=T):
    return '<text x="%s" y="%s" text-anchor="middle" font-size="%s" fill="%s" %s>%s</text>' % (x, y, tam, color, F, t)


ROJO, VERDE, AZUL, AMARILLO, MORADO, NARANJA, ROSA, CAFE = (
    ('#e9775f', '#f3a48f'), ('#7fb069', '#a6cf8f'), ('#5b98da', '#8bb9e8'), ('#f2c14e', '#f7d98a'),
    ('#9b7bc8', '#bba3dc'), ('#f29a52', '#f7bb85'), ('#ec8fa8', '#f4b5c6'), ('#b98a5e', '#d3ad86'))

I = {}

I['frutas'] = fondo(*ROJO) + sombra() + d('uva', 46, 14, .46) + d('naranja', 10, 26, .5) + d('manzana', 24, 26, .62)
I['cortar'] = fondo(*VERDE) + sombra() + d('sandia', 12, 22, .72) + \
    '<path d="M14 82 L 86 14" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' \
    '<path d="M14 82 L 86 14" stroke="%s" stroke-width="2" stroke-linecap="round"/>' % T
I['brincos'] = fondo(*AZUL) + '<rect x="18" y="74" width="64" height="12" rx="6" fill="#8cc26a" stroke="%s" stroke-width="3"/>' % T + \
    d('rana', 24, 22, .54) + '<path d="M14 40 C 16 30, 22 26, 26 26 M 84 40 C 82 30, 76 26, 72 26" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
I['topos'] = fondo(*CAFE) + '<ellipse cx="50" cy="80" rx="34" ry="10" fill="#5a3a24" stroke="%s" stroke-width="3"/>' % T + \
    '<path d="M18 80 L 18 100 L 82 100 L 82 80 Z" fill="#b98a5e"/>' + d('topo', 22, 24, .56) + \
    '<ellipse cx="50" cy="82" rx="34" ry="9" fill="none" stroke="%s" stroke-width="3"/>' % T
I['globos'] = fondo(*AZUL) + d('globo', 4, 22, .5, -12) + d('globo', 44, 18, .5, 12) + d('globo', 22, 8, .58)
I['ladrillos'] = fondo(*MORADO) + ''.join(
    '<rect x="%s" y="%s" width="20" height="10" rx="2" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, c, T)
    for (x, y, c) in [(16, 18, '#e9775f'), (40, 18, '#f2c14e'), (64, 18, '#7fb069'),
                      (28, 32, '#5b98da'), (52, 32, '#ec8fa8')]) + \
    '<circle cx="58" cy="60" r="6" fill="#fff" stroke="%s" stroke-width="2.5"/>' \
    '<rect x="30" y="78" width="40" height="9" rx="4.5" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (T, T)

I['bloques'] = fondo(*NARANJA) + ''.join(
    '<rect x="%s" y="%s" width="16" height="16" rx="3" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, c, T)
    for (x, y, c) in [(18, 22, '#5b98da'), (34, 22, '#5b98da'), (50, 22, '#5b98da'), (34, 38, '#5b98da'),
                      (58, 46, '#7fb069'), (58, 62, '#7fb069'), (74, 62, '#7fb069'),
                      (18, 54, '#e9775f'), (34, 54, '#e9775f'), (18, 70, '#e9775f'), (34, 70, '#e9775f')])
I['mahjong'] = fondo(*VERDE) + ''.join(
    '<rect x="%s" y="%s" width="34" height="44" rx="5" fill="#f7efdc" stroke="%s" stroke-width="2.5"/>'
    '<rect x="%s" y="%s" width="34" height="5" fill="#7fb069" stroke="%s" stroke-width="2.5"/>' % (x, y, T, x, y + 39, T)
    for (x, y) in [(18, 30), (48, 30), (33, 18)]) + d('flor', 36, 22, .28) + d('rosa', 21, 34, .28) + d('girasol', 51, 34, .28)
_s = ''
for i, n in enumerate(['5', '', '3', '', '9', '', '7', '1', '']):
    x, y = 22 + (i % 3) * 19, 22 + (i // 3) * 19
    _s += '<rect x="%s" y="%s" width="19" height="19" fill="#fffaf0" stroke="%s" stroke-width="1.5"/>' % (x, y, T)
    if n:
        _s += texto(x + 9.5, y + 15.5, n, 15, '#2f5f9e' if n in '19' else T)
I['sudoku'] = fondo(*AZUL) + _s + '<rect x="22" y="22" width="57" height="57" fill="none" stroke="%s" stroke-width="3.5" rx="2"/>' % T
I['buscaminas'] = fondo(*VERDE) + sombra() + d('bomba', 6, 28, .6) + d('bandera', 48, 8, .5)
_t = ''
for i, n in enumerate(['1', '2', '3', '4', '5', '6', '7', '8', '']):
    x, y = 20 + (i % 3) * 21, 20 + (i // 3) * 21
    if n:
        _t += '<rect x="%s" y="%s" width="19" height="19" rx="4" fill="#f7d98a" stroke="%s" stroke-width="2.5"/>' % (x, y, T)
        _t += texto(x + 9.5, y + 15, n, 14)
I['deslizar'] = fondo(*MORADO) + '<rect x="16" y="16" width="70" height="70" rx="8" fill="#6a4f94" stroke="%s" stroke-width="3"/>' % T + _t
I['laberinto'] = fondo(*VERDE) + '<rect x="14" y="14" width="72" height="72" rx="6" fill="#fffaf0" stroke="%s" stroke-width="3"/>' % T + \
    '<path d="M14 34 L 50 34 M 32 34 L 32 60 M 50 52 L 86 52 M 68 14 L 68 34 M 50 70 L 50 86 M 14 70 L 32 70" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % T + \
    d('catarina', 16, 52, .26) + d('flor', 64, 62, .24)

I['solitario'] = fondo(*VERDE) + \
    '<g transform="rotate(-14 50 50)"><rect x="18" y="18" width="40" height="58" rx="5" fill="#fffaf0" stroke="%s" stroke-width="2.5"/>%s%s</g>' % (T, texto(28, 34, 'K', 12), texto(38, 58, '&#9827;', 24)) + \
    '<g transform="rotate(10 50 50)"><rect x="42" y="22" width="40" height="58" rx="5" fill="#fffaf0" stroke="%s" stroke-width="2.5"/>%s%s</g>' % (T, texto(52, 38, 'A', 12, '#d23a3a'), texto(62, 64, '&#9829;', 26, '#d23a3a'))
I['memorama'] = fondo(*ROSA) + \
    '<g transform="rotate(-10 50 50)"><rect x="12" y="22" width="38" height="52" rx="6" fill="#c25b7a" stroke="%s" stroke-width="2.5"/>' \
    '<path d="M31 36 L 37 48 L 31 60 L 25 48 Z" fill="#f4b5c6" stroke="%s" stroke-width="2"/></g>' % (T, T) + \
    '<g transform="rotate(8 50 50)"><rect x="48" y="22" width="38" height="52" rx="6" fill="#fffaf0" stroke="%s" stroke-width="2.5"/></g>' % T + d('gato', 52, 32, .32, 8)
_dm = ''
for f in range(4):
    for c in range(4):
        _dm += '<rect x="%s" y="%s" width="16" height="16" fill="%s"/>' % (18 + c * 16, 18 + f * 16, '#7a4a26' if (f + c) % 2 else '#f3e1bf')
I['damas'] = fondo(*CAFE) + _dm + '<rect x="18" y="18" width="64" height="64" fill="none" stroke="%s" stroke-width="3"/>' % T + \
    '<circle cx="42" cy="42" r="6.5" fill="#d23a3a" stroke="%s" stroke-width="2.5"/><circle cx="58" cy="58" r="6.5" fill="#2c2c2c" stroke="%s" stroke-width="2.5"/>' % (T, T) + \
    '<circle cx="26" cy="74" r="6.5" fill="#d23a3a" stroke="%s" stroke-width="2.5"/><circle cx="74" cy="26" r="6.5" fill="#2c2c2c" stroke="%s" stroke-width="2.5"/>' % (T, T)
I['reversi'] = fondo(*VERDE) + '<rect x="18" y="18" width="64" height="64" rx="6" fill="#3f8a4a" stroke="%s" stroke-width="3"/>' % T + \
    '<path d="M50 18 L 50 82 M 18 50 L 82 50 M 34 18 L 34 82 M 66 18 L 66 82 M 18 34 L 82 34 M 18 66 L 82 66" stroke="#2e6a38" stroke-width="1.5"/>' + \
    ''.join('<circle cx="%s" cy="%s" r="12" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, c, T)
            for (x, y, c) in [(42, 42, '#fffaf0'), (58, 42, '#2c2c2c'), (42, 58, '#2c2c2c'), (58, 58, '#fffaf0')])
_c4 = ''
for f in range(4):
    for c in range(4):
        col = {(3, 0): '#d23a3a', (3, 1): '#f2c14e', (2, 1): '#d23a3a', (3, 2): '#d23a3a', (2, 2): '#f2c14e', (1, 2): '#d23a3a', (3, 3): '#f2c14e'}.get((f, c), '#fffaf0')
        _c4 += '<circle cx="%s" cy="%s" r="6.5" fill="%s" stroke="%s" stroke-width="2"/>' % (29 + c * 14, 31 + f * 14, col, T)
I['cuatro'] = fondo(*AZUL) + '<rect x="18" y="20" width="64" height="62" rx="8" fill="#2f6fb6" stroke="%s" stroke-width="3"/>' % T + _c4
I['gato'] = fondo(*AMARILLO) + '<path d="M40 18 L 40 82 M 60 18 L 60 82 M 18 40 L 82 40 M 18 60 L 82 60" stroke="%s" stroke-width="4.5" stroke-linecap="round"/>' % T + \
    '<path d="M22 22 L 34 34 M 34 22 L 22 34 M 66 66 L 78 78 M 78 66 L 66 78" stroke="#d23a3a" stroke-width="5" stroke-linecap="round"/>' + \
    '<circle cx="50" cy="50" r="6.5" fill="none" stroke="#2f6fb6" stroke-width="4.5"/><circle cx="72" cy="28" r="6.5" fill="none" stroke="#2f6fb6" stroke-width="4.5"/>'

_sp = ''
L = 'SOLMARFLORTEAZUCAR'
for i in range(16):
    x, y = 23 + (i % 4) * 18, 30 + (i // 4) * 18
    _sp += texto(x, y, L[i], 13)
I['sopa'] = fondo(*AMARILLO) + '<rect x="12" y="14" width="76" height="74" rx="8" fill="#fffaf0" stroke="%s" stroke-width="3"/>' % T + \
    '<rect x="14" y="35" width="72" height="16" rx="8" fill="#f7d98a" stroke="#e9775f" stroke-width="3"/>' + _sp
I['palabra'] = fondo(*ROSA) + d('flor', 26, 8, .48) + \
    ''.join('<rect x="%s" y="66" width="16" height="20" rx="3" fill="#fffaf0" stroke="%s" stroke-width="2.5"/>' % (14 + i * 19, T) for i in range(4)) + \
    texto(41, 82, 'O', 15) + texto(79, 82, 'A', 15)
I['ordena'] = fondo(*NARANJA) + d('gato', 28, 6, .44) + ''.join(
    '<g transform="rotate(%s %s 74)"><rect x="%s" y="62" width="18" height="22" rx="4" fill="#fffaf0" stroke="%s" stroke-width="2.5"/>%s</g>'
    % (r, x + 9, x, T, texto(x + 9, 79, l, 15)) for (x, l, r) in [(10, 'T', -8), (30, 'G', 6), (52, 'O', -4), (72, 'A', 8)])
I['preguntas'] = fondo(*MORADO) + \
    '<path d="M16 22 C 16 16, 20 14, 26 14 L 74 14 C 80 14, 84 16, 84 22 L 84 62 C 84 68, 80 70, 74 70 L 44 70 L 28 86 L 30 70 L 26 70 C 20 70, 16 68, 16 62 Z" fill="#fffaf0" stroke="%s" stroke-width="3"/>' % T + \
    texto(50, 62, '?', 50, '#6a4f94')
I['cuentas'] = fondo(*AZUL) + ''.join(
    '<rect x="%s" y="%s" width="30" height="30" rx="7" fill="%s" stroke="%s" stroke-width="2.5"/>%s' % (x, y, c, T, texto(x + 15, y + 23, t, 22))
    for (x, y, c, t) in [(14, 16, '#fffaf0', '2'), (56, 16, '#fffaf0', '3'), (35, 56, '#f7d98a', '5')]) + \
    texto(50, 40, '+', 24, '#fff') + texto(25, 80, '=', 24, '#fff')
I['colores'] = '<rect width="100" height="100" fill="#4a4458"/>' + ''.join(
    '<path d="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (p, c, T) for (p, c) in [
        ('M48 48 L 48 12 C 28 12, 12 28, 12 48 Z', '#7fb069'), ('M52 48 L 52 12 C 72 12, 88 28, 88 48 Z', '#e9775f'),
        ('M48 52 L 48 88 C 28 88, 12 72, 12 52 Z', '#f2c14e'), ('M52 52 L 52 88 C 72 88, 88 72, 88 52 Z', '#5b98da')]) + \
    '<circle cx="50" cy="50" r="13" fill="#4a4458" stroke="%s" stroke-width="3"/>' % T
I['pintar'] = fondo(*ROSA) + \
    '<path d="M50 14 C 22 14, 10 34, 12 54 C 14 74, 30 86, 50 86 C 60 86, 62 78, 58 72 C 54 66, 58 60, 66 60 L 74 60 C 84 60, 90 52, 88 42 C 84 24, 70 14, 50 14 Z" fill="#f7e3c4" stroke="%s" stroke-width="3"/>' % T + \
    ''.join('<circle cx="%s" cy="%s" r="7" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, c, T)
            for (x, y, c) in [(32, 34, '#e9775f'), (50, 28, '#f2c14e'), (68, 36, '#7fb069'), (28, 56, '#5b98da'), (40, 72, '#9b7bc8')])
I['piano'] = fondo(*AMARILLO) + '<rect x="12" y="34" width="76" height="52" rx="6" fill="#fffaf0" stroke="%s" stroke-width="3"/>' % T + \
    ''.join('<path d="M%s 34 L %s 86" stroke="%s" stroke-width="2.5"/>' % (x, x, T) for x in [27, 42, 58, 73]) + \
    ''.join('<rect x="%s" y="34" width="9" height="30" rx="2" fill="%s"/>' % (x, T) for x in [22.5, 37.5, 68.5]) + d('nota', 54, 2, .32)
I['tiendita'] = '<rect width="100" height="100" fill="#3d5a36"/><circle cx="50" cy="48" r="40" fill="#557a4b"/>' + \
    sombra(50, 86, 34) + d('dado', 52, 40, .4, 12) + d('manzana', 10, 36, .44) + d('flor', 32, 10, .42) + \
    '<g fill="#fff" fill-opacity=".25"><circle cx="12" cy="14" r="3"/><circle cx="88" cy="18" r="2.5"/><circle cx="90" cy="86" r="3"/></g>'

# juegos nuevos
I['loteria'] = fondo(*ROJO) + '<g transform="rotate(-6 50 50)"><rect x="20" y="10" width="60" height="80" rx="6" fill="#fffaf0" stroke="%s" stroke-width="3"/>' % T + \
    '<rect x="26" y="16" width="48" height="56" fill="#f7d98a" stroke="%s" stroke-width="2"/>' % T + d('rosa', 26, 18, .48) + \
    texto(50, 84, 'LA ROSA', 9.5) + '</g>' + '<circle cx="84" cy="20" r="9" fill="#7a4a26" stroke="%s" stroke-width="2.5"/>' % T
_dom = ''
for (x, y, r, a, b) in [(14, 30, -12, [(1, 1)], [(0, 0), (2, 2), (1, 1)]), (50, 24, 10, [(0, 0), (2, 2)], [(0, 0), (0, 2), (2, 0), (2, 2)])]:
    pts = ''.join('<circle cx="%s" cy="%s" r="2.8" fill="%s"/>' % (x + 7 + i * 7, y + 7 + j * 7, T) for (i, j) in a)
    pts += ''.join('<circle cx="%s" cy="%s" r="2.8" fill="%s"/>' % (x + 7 + i * 7, y + 37 + j * 7, T) for (i, j) in b)
    _dom += '<g transform="rotate(%s %s %s)"><rect x="%s" y="%s" width="28" height="58" rx="5" fill="#fffaf0" stroke="%s" stroke-width="3"/>' \
            '<path d="M%s %s L %s %s" stroke="%s" stroke-width="2.5"/>%s</g>' % (r, x + 14, y + 29, x, y, T, x + 4, y + 29, x + 24, y + 29, T, pts)
I['domino'] = fondo(*CAFE) + sombra() + _dom
I['burbujas'] = fondo(*AZUL) + ''.join(
    '<circle cx="%s" cy="%s" r="11" fill="%s" stroke="%s" stroke-width="2.5"/><circle cx="%s" cy="%s" r="3" fill="#fff" fill-opacity=".6"/>' % (x, y, c, T, x - 4, y - 4)
    for (x, y, c) in [(28, 22, '#e9775f'), (50, 22, '#f2c14e'), (72, 22, '#7fb069'), (39, 41, '#f2c14e'), (61, 41, '#e9775f'), (50, 80, '#7fb069')]) + \
    '<path d="M50 68 L 50 56" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-dasharray="3 4"/>'
_rc = ''
cols = ['#e9775f', '#f2c14e', '#5b98da', '#7fb069']
pat = [0, 1, 2, 2, 3, 1, 2, 2, 0, 0, 3, 2, 1, 0, 0, 3]
for i in range(16):
    x, y = 18 + (i % 4) * 16.5, 18 + (i // 4) * 16.5
    _rc += '<rect x="%s" y="%s" width="15" height="15" rx="4" fill="%s" stroke="%s" stroke-width="2.2"/>' % (x, y, cols[pat[i]], T)
I['racimos'] = fondo(*MORADO) + _rc + '<path d="M50 18 L 82 18 L 82 51 L 66 51 L 66 34 L 50 34 Z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/>'

# Parchís: tablero en cruz con las 4 casas de color y dos fichas
_pc = ''
for (x, y, c) in [(16, 16, '#e9775f'), (60, 16, '#7fb069'), (60, 60, '#f2c14e'), (16, 60, '#5b98da')]:
    _pc += '<rect x="%s" y="%s" width="24" height="24" rx="3" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, c, T)
    _pc += '<circle cx="%s" cy="%s" r="6" fill="#fffaf0" stroke="%s" stroke-width="2"/>' % (x + 12, y + 12, T)
_pc += '<path d="M40 16 L 60 16 L 60 40 L 84 40 L 84 60 L 60 60 L 60 84 L 40 84 L 40 60 L 16 60 L 16 40 L 40 40 Z" fill="#fffaf0" stroke="%s" stroke-width="2.5"/>' % T
_pc += '<path d="M40 40 L 60 60 M 60 40 L 40 60" stroke="%s" stroke-width="2"/>' % T
_pc += '<path d="M40 40 L 50 50 L 40 60 Z" fill="#e9775f"/><path d="M40 40 L 50 50 L 60 40 Z" fill="#7fb069"/>' \
       '<path d="M60 40 L 50 50 L 60 60 Z" fill="#f2c14e"/><path d="M40 60 L 50 50 L 60 60 Z" fill="#5b98da"/>'
_pc += '<rect x="40" y="40" width="20" height="20" fill="none" stroke="%s" stroke-width="2.5"/>' % T
I['parchis'] = fondo(*MORADO) + sombra(50, 90, 34) + _pc + \
    '<circle cx="28" cy="50" r="7" fill="#e9775f" stroke="%s" stroke-width="2.5"/><circle cx="72" cy="50" r="7" fill="#5b98da" stroke="%s" stroke-width="2.5"/>' % (T, T)


def svg(nombre, lado=180):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 100 100">%s</svg>'
            % (lado, lado, I[nombre]))
