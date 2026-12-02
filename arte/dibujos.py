# -*- coding: utf-8 -*-
"""Dibujos propios de la Sala de juegos (reemplazan a los emojis).

Todos en un cuadro de 100x100, con el mismo estilo: contorno café oscuro,
colores planos y un brillo blanco. Se convierten a PNG con render.py.
"""

T = '#3a2a1f'   # tinta del contorno
B = 'fill="#fff" fill-opacity=".55" stroke="none"'   # brillo


def g(cuerpo, ancho=3.5):
    return ('<g stroke="%s" stroke-width="%s" stroke-linejoin="round" '
            'stroke-linecap="round">%s</g>' % (T, ancho, cuerpo))


def hoja(x, y, ang=0, s=1.0, color='#6aa84f'):
    return ('<path transform="translate(%s %s) rotate(%s) scale(%s)" '
            'd="M0 0 C 6 -12, 20 -14, 26 -10 C 20 -1, 9 3, 0 0 Z" fill="%s"/>'
            '<path transform="translate(%s %s) rotate(%s) scale(%s)" d="M2 -1 L 19 -8" '
            'fill="none" stroke-width="2"/>' % (x, y, ang, s, color, x, y, ang, s))


def ojos(x1, x2, y, r=4.5):
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>'
            '<circle cx="%s" cy="%s" r="1.6" fill="#fff" stroke="none"/>'
            '<circle cx="%s" cy="%s" r="1.6" fill="#fff" stroke="none"/>'
            % (x1, y, r, T, x2, y, r, T, x1 + 1.4, y - 1.5, x2 + 1.4, y - 1.5))


def mejillas(x1, x2, y, c='#f08a8a'):
    return ('<ellipse cx="%s" cy="%s" rx="5" ry="3.2" fill="%s" fill-opacity=".7" stroke="none"/>'
            '<ellipse cx="%s" cy="%s" rx="5" ry="3.2" fill="%s" fill-opacity=".7" stroke="none"/>'
            % (x1, y, c, x2, y, c))


D = {}

# ---------------------------------------------------------------- frutas
D['manzana'] = g(
    '<path d="M50 31 C 38 20, 13 24, 13 51 C 13 75, 31 93, 44 90 C 47 89, 53 89, 56 90 '
    'C 69 93, 87 75, 87 51 C 87 24, 62 20, 50 31 Z" fill="#d8402f"/>'
    '<path d="M50 31 C 50 23, 52 16, 57 10" fill="none" stroke-width="4.5"/>'
    + hoja(54, 22, -20, 0.95) +
    '<ellipse cx="29" cy="48" rx="5.5" ry="11" transform="rotate(20 29 48)" %s/>' % B)

D['naranja'] = g(
    '<circle cx="50" cy="55" r="36" fill="#f29a2e"/>'
    '<circle cx="50" cy="21" r="3" fill="#a5651d" stroke-width="2"/>'
    + hoja(52, 19, -30, 0.9) +
    '<g fill="#d9801f" stroke="none"><circle cx="66" cy="60" r="1.6"/><circle cx="58" cy="74" r="1.6"/>'
    '<circle cx="72" cy="46" r="1.6"/><circle cx="40" cy="78" r="1.6"/><circle cx="74" cy="70" r="1.6"/></g>'
    '<ellipse cx="34" cy="44" rx="6" ry="10" transform="rotate(30 34 44)" %s/>' % B)

D['limon'] = g(
    '<path d="M13 58 C 9 54, 11 47, 16 46 C 20 30, 38 20, 56 20 C 64 15, 72 15, 77 20 '
    'C 82 18, 89 22, 87 29 C 93 46, 82 70, 62 79 C 52 84, 38 85, 28 79 C 22 82, 14 78, 13 72 '
    'C 10 67, 11 61, 13 58 Z" fill="#f4d23c"/>'
    '<ellipse cx="38" cy="42" rx="12" ry="5" transform="rotate(-30 38 42)" %s/>' % B)

_u = ''
for (x, y) in [(31, 36), (50, 34), (69, 36), (40, 53), (60, 53), (50, 71), (31, 54)][:6] + [(69, 54)]:
    pass
for (x, y) in [(30, 37), (50, 35), (70, 37), (40, 54), (60, 54), (50, 72)]:
    _u += '<circle cx="%s" cy="%s" r="11.5" fill="#7d4bab"/>' % (x, y)
    _u += '<circle cx="%s" cy="%s" r="3" %s/>' % (x - 4, y - 4, B)
D['uva'] = g('<path d="M50 24 C 50 16, 54 10, 60 7" fill="none" stroke-width="4"/>'
             + hoja(52, 18, -10, 0.9) + _u)

D['sandia'] = g(
    '<g transform="rotate(-12 50 50)">'
    '<path d="M8 34 A42 42 0 0 0 92 34 Z" fill="#3f8a3a"/>'
    '<path d="M15 34 A35 35 0 0 0 85 34 Z" fill="#e8f3c9" stroke="none"/>'
    '<path d="M19 34 A31 31 0 0 0 81 34 Z" fill="#ec4a52" stroke="none"/>'
    '<path d="M8 34 L 92 34" fill="none"/>'
    '<g fill="%s" stroke="none">'
    '<ellipse cx="34" cy="46" rx="2.3" ry="3.6"/><ellipse cx="50" cy="51" rx="2.3" ry="3.6"/>'
    '<ellipse cx="66" cy="46" rx="2.3" ry="3.6"/><ellipse cx="42" cy="60" rx="2.3" ry="3.6"/>'
    '<ellipse cx="58" cy="60" rx="2.3" ry="3.6"/></g></g>' % T)

D['fresa'] = g(
    '<path d="M50 93 C 30 85, 13 61, 17 42 C 21 29, 39 27, 50 33 C 61 27, 79 29, 83 42 '
    'C 87 61, 70 85, 50 93 Z" fill="#e03a44"/>'
    '<g fill="#ffe27a" stroke="none">'
    '<ellipse cx="33" cy="48" rx="1.8" ry="2.8"/><ellipse cx="50" cy="48" rx="1.8" ry="2.8"/>'
    '<ellipse cx="67" cy="48" rx="1.8" ry="2.8"/><ellipse cx="41" cy="62" rx="1.8" ry="2.8"/>'
    '<ellipse cx="59" cy="62" rx="1.8" ry="2.8"/><ellipse cx="50" cy="76" rx="1.8" ry="2.8"/>'
    '<ellipse cx="30" cy="62" rx="1.8" ry="2.8"/><ellipse cx="70" cy="62" rx="1.8" ry="2.8"/></g>'
    '<path d="M50 36 L 38 38 L 28 30 L 41 29 L 40 19 L 50 27 L 60 19 L 59 29 L 72 30 L 62 38 Z" fill="#5e9e45"/>'
    '<path d="M50 27 L 50 14" fill="none" stroke-width="4"/>')

D['pina'] = g(
    '<path d="M50 36 L 38 10 L 47 22 L 50 4 L 53 22 L 62 10 Z" fill="#5e9e45"/>'
    '<path d="M50 38 L 26 22 L 42 28 Z M50 38 L 74 22 L 58 28 Z" fill="#4f8a3a"/>'
    '<ellipse cx="50" cy="64" rx="25" ry="30" fill="#f2b33d"/>'
    '<g fill="none" stroke="#c98320" stroke-width="2.2">'
    '<path d="M30 48 L 62 92 M 26 62 L 50 94 M 38 38 L 73 84 M 52 35 L 75 66"/>'
    '<path d="M70 48 L 38 92 M 74 62 L 50 94 M 62 38 L 27 84 M 48 35 L 25 66"/></g>'
    '<ellipse cx="50" cy="64" rx="25" ry="30" fill="none"/>'
    '<ellipse cx="36" cy="56" rx="4" ry="9" %s/>' % B)

D['durazno'] = g(
    '<path d="M50 30 C 34 20, 12 30, 14 56 C 16 80, 36 92, 50 88 C 64 92, 84 80, 86 56 '
    'C 88 30, 66 20, 50 30 Z" fill="#f6a173"/>'
    '<path d="M50 32 C 44 48, 44 68, 50 86" fill="none" stroke="#d9734d" stroke-width="2.5"/>'
    + hoja(52, 28, -35, 1.0) +
    '<ellipse cx="30" cy="50" rx="6" ry="10" transform="rotate(20 30 50)" %s/>' % B)

D['pera'] = g(
    '<path d="M50 18 C 40 18, 38 30, 38 40 C 38 48, 22 54, 22 70 C 22 86, 36 93, 50 93 '
    'C 64 93, 78 86, 78 70 C 78 54, 62 48, 62 40 C 62 30, 60 18, 50 18 Z" fill="#b9cf43"/>'
    '<path d="M50 19 C 50 13, 52 9, 56 6" fill="none" stroke-width="4"/>'
    + hoja(52, 14, -15, 0.8) +
    '<ellipse cx="34" cy="68" rx="5" ry="10" transform="rotate(15 34 68)" %s/>' % B)

D['platano'] = g(
    '<path d="M22 22 C 14 50, 30 82, 66 86 C 80 87, 90 82, 92 76 C 76 80, 50 72, 40 52 '
    'C 34 40, 34 30, 32 22 Z" fill="#f5d547"/>'
    '<path d="M38 30 C 40 54, 56 72, 84 78" fill="none" stroke="#d6aa2b" stroke-width="2.5"/>'
    '<path d="M22 22 L 21 14 L 31 13 L 32 22 Z" fill="#8a6a2f"/>'
    '<path d="M92 76 L 95 80" fill="none" stroke-width="4"/>')

D['cereza'] = g(
    '<path d="M32 66 C 36 44, 46 26, 64 12 M 68 64 C 66 44, 66 26, 64 12" fill="none" stroke="#6b4a2a" stroke-width="3.5"/>'
    + hoja(64, 13, 10, 1.0) +
    '<circle cx="30" cy="70" r="17" fill="#c8243a"/><circle cx="70" cy="68" r="17" fill="#c8243a"/>'
    '<circle cx="24" cy="64" r="4" %s/><circle cx="64" cy="62" r="4" %s/>' % (B, B))

D['jitomate'] = g(
    '<path d="M50 28 C 30 26, 12 38, 14 58 C 16 80, 34 90, 50 90 C 66 90, 84 80, 86 58 '
    'C 88 38, 70 26, 50 28 Z" fill="#e2452f"/>'
    '<path d="M50 34 L 36 38 L 30 28 L 43 30 L 50 20 L 57 30 L 70 28 L 64 38 Z" fill="#5e9e45"/>'
    '<ellipse cx="30" cy="52" rx="5" ry="9" transform="rotate(25 30 52)" %s/>' % B)

D['elote'] = g(
    '<g transform="rotate(-25 50 50)">'
    '<path d="M50 6 C 64 6, 68 30, 66 56 C 64 74, 58 82, 50 82 C 42 82, 36 74, 34 56 C 32 30, 36 6, 50 6 Z" fill="#f7cf3c"/>'
    '<g fill="none" stroke="#d29b1f" stroke-width="2"><path d="M42 12 L 40 78 M 50 7 L 50 82 M 58 12 L 60 78"/>'
    '<path d="M36 24 L 64 24 M 34 38 L 66 38 M 34 52 L 66 52 M 36 66 L 64 66"/></g>'
    '<path d="M50 6 C 64 6, 68 30, 66 56 C 64 74, 58 82, 50 82 C 42 82, 36 74, 34 56 C 32 30, 36 6, 50 6 Z" fill="none"/>'
    '<path d="M50 96 C 30 92, 22 70, 26 44 C 34 62, 42 74, 50 80 Z" fill="#7fb24f"/>'
    '<path d="M50 96 C 70 92, 78 70, 74 44 C 66 62, 58 74, 50 80 Z" fill="#6aa84f"/></g>')


_m = ''
for (x, y) in [(36, 46), (64, 46), (50, 70)]:
    _m += '<circle cx="%s" cy="%s" r="17" fill="#4b6fc4"/>' % (x, y)
    _m += '<path d="M%s %s l 3 -4 l 3 4 l -3 3 Z" fill="#2c4a8f" stroke-width="2"/>' % (x - 3, y - 2)
    _m += '<circle cx="%s" cy="%s" r="4" %s/>' % (x - 7, y - 7, B)
D['mora'] = g(_m + '<path d="M50 30 C 50 22, 54 16, 60 13" fill="none" stroke-width="4"/>' + hoja(52, 22, -20, 0.9))

# ---------------------------------------------------------------- animales
D['gato'] = g(
    '<path d="M18 40 L 22 10 L 42 28 Z M82 40 L 78 10 L 58 28 Z" fill="#e8964a"/>'
    '<path d="M24 32 L 25 18 L 35 27 Z M76 32 L 75 18 L 65 27 Z" fill="#f6b8a8" stroke="none"/>'
    '<ellipse cx="50" cy="56" rx="38" ry="33" fill="#e8964a"/>'
    '<path d="M50 24 L 50 34 M 40 25 L 42 33 M 60 25 L 58 33" fill="none" stroke="#b9682b" stroke-width="3"/>'
    + ojos(36, 64, 52, 5) + mejillas(28, 72, 66) +
    '<path d="M46 62 L 54 62 L 50 67 Z" fill="#e57b8c" stroke-width="2.5"/>'
    '<path d="M50 67 C 50 72, 44 74, 41 71 M 50 67 C 50 72, 56 74, 59 71" fill="none" stroke-width="2.5"/>'
    '<path d="M14 60 L 30 62 M 14 70 L 30 67 M 86 60 L 70 62 M 86 70 L 70 67" fill="none" stroke-width="2"/>')

D['perro'] = g(
    '<ellipse cx="50" cy="54" rx="33" ry="34" fill="#d8ab78"/>'
    '<path d="M22 28 C 8 30, 6 56, 14 66 C 20 72, 26 60, 26 50 Z" fill="#8c5a36"/>'
    '<path d="M78 28 C 92 30, 94 56, 86 66 C 80 72, 74 60, 74 50 Z" fill="#8c5a36"/>'
    '<ellipse cx="62" cy="44" rx="10" ry="9" fill="#f1dcc0" stroke="none"/>'
    + ojos(38, 62, 46, 5) +
    '<ellipse cx="50" cy="70" rx="17" ry="13" fill="#f1dcc0"/>'
    '<ellipse cx="50" cy="63" rx="7" ry="5" fill="%s"/>'
    '<path d="M50 68 L 50 73 M 42 74 C 46 78, 54 78, 58 74" fill="none" stroke-width="2.5"/>'
    '<path d="M46 77 C 46 86, 54 86, 54 77 Z" fill="#e57b8c" stroke-width="2.5"/>' % T)

D['conejo'] = g(
    '<path d="M34 46 C 22 30, 24 4, 34 4 C 44 4, 46 30, 44 44 Z" fill="#f1ece4"/>'
    '<path d="M66 46 C 78 30, 76 4, 66 4 C 56 4, 54 30, 56 44 Z" fill="#f1ece4"/>'
    '<path d="M35 38 C 29 26, 30 12, 34 12 C 38 12, 40 26, 39 38 Z M65 38 C 71 26, 70 12, 66 12 C 62 12, 60 26, 61 38 Z" fill="#f6b8c0" stroke="none"/>'
    '<ellipse cx="50" cy="64" rx="32" ry="28" fill="#f1ece4"/>'
    + ojos(38, 62, 60, 4.8) + mejillas(29, 71, 72) +
    '<path d="M46 68 L 54 68 L 50 72 Z" fill="#e57b8c" stroke-width="2.5"/>'
    '<path d="M50 72 L 50 77 M 44 79 L 50 77 L 56 79" fill="none" stroke-width="2.5"/>'
    '<rect x="46" y="77" width="8" height="6" rx="1" fill="#fff" stroke-width="2"/>')

D['raton'] = g(
    '<circle cx="24" cy="32" r="18" fill="#a4a4b2"/><circle cx="76" cy="32" r="18" fill="#a4a4b2"/>'
    '<circle cx="24" cy="32" r="10" fill="#f6b8c0" stroke="none"/><circle cx="76" cy="32" r="10" fill="#f6b8c0" stroke="none"/>'
    '<path d="M50 30 C 76 30, 84 54, 74 72 C 66 84, 56 90, 50 92 C 44 90, 34 84, 26 72 C 16 54, 24 30, 50 30 Z" fill="#b8b8c6"/>'
    + ojos(39, 61, 56, 4.5) +
    '<circle cx="50" cy="80" r="5" fill="#e57b8c" stroke-width="2.5"/>'
    '<path d="M20 74 L 38 76 M 22 84 L 38 80 M 80 74 L 62 76 M 78 84 L 62 80" fill="none" stroke-width="2"/>')

D['topo'] = g(
    '<path d="M18 92 C 16 50, 30 22, 50 22 C 70 22, 84 50, 82 92 Z" fill="#8a6549"/>'
    '<ellipse cx="50" cy="68" rx="20" ry="16" fill="#c9a483" stroke="none"/>'
    + ojos(39, 61, 50, 3.6) + mejillas(32, 68, 62) +
    '<ellipse cx="50" cy="62" rx="9" ry="7" fill="#f08a9a"/>'
    '<path d="M44 74 C 47 78, 53 78, 56 74" fill="none" stroke-width="2.5"/>'
    '<path d="M24 80 L 18 74 M 24 80 L 16 82 M 24 80 L 20 88 M 76 80 L 82 74 M 76 80 L 84 82 M 76 80 L 80 88" fill="none" stroke-width="3"/>'
    '<ellipse cx="34" cy="36" rx="5" ry="7" %s/>' % B)

D['cerdo'] = g(
    '<path d="M20 36 L 16 12 L 38 24 Z M80 36 L 84 12 L 62 24 Z" fill="#f0a0aa"/>'
    '<ellipse cx="50" cy="56" rx="38" ry="34" fill="#f6b8c0"/>'
    + ojos(36, 64, 46, 4.5) +
    '<ellipse cx="50" cy="66" rx="16" ry="12" fill="#ef9aa6"/>'
    '<ellipse cx="44" cy="66" rx="3" ry="4.5" fill="%s" stroke="none"/><ellipse cx="56" cy="66" rx="3" ry="4.5" fill="%s" stroke="none"/>'
    '<path d="M42 82 C 46 85, 54 85, 58 82" fill="none" stroke-width="2.5"/>' % (T, T))

D['vaca'] = g(
    '<path d="M24 30 C 16 26, 12 16, 16 12 C 20 18, 26 20, 30 22 Z M76 30 C 84 26, 88 16, 84 12 C 80 18, 74 20, 70 22 Z" fill="#f3e6c8"/>'
    '<ellipse cx="14" cy="42" rx="10" ry="6" transform="rotate(-20 14 42)" fill="#fff"/>'
    '<ellipse cx="86" cy="42" rx="10" ry="6" transform="rotate(20 86 42)" fill="#fff"/>'
    '<path d="M50 22 C 72 22, 78 40, 76 58 C 74 70, 68 74, 50 74 C 32 74, 26 70, 24 58 C 22 40, 28 22, 50 22 Z" fill="#fff"/>'
    '<path d="M28 34 C 34 28, 44 30, 42 40 C 40 48, 30 48, 26 44 Z" fill="%s" stroke="none"/>'
    '<path d="M70 50 C 76 48, 77 58, 74 62 C 70 62, 66 56, 70 50 Z" fill="%s" stroke="none"/>' % (T, T)
    + ojos(38, 62, 48, 4.5) +
    '<ellipse cx="50" cy="76" rx="22" ry="15" fill="#f6b8c0"/>'
    '<ellipse cx="42" cy="76" rx="3" ry="4" fill="%s" stroke="none"/><ellipse cx="58" cy="76" rx="3" ry="4" fill="%s" stroke="none"/>' % (T, T))

D['gallina'] = g(
    '<path d="M30 30 C 28 18, 36 14, 40 20 C 42 12, 52 12, 52 20 C 58 16, 64 22, 58 30 Z" fill="#e2392f"/>'
    '<path d="M22 66 C 20 40, 34 26, 48 28 C 64 30, 66 46, 62 54 C 72 50, 82 40, 88 44 '
    'C 90 64, 80 86, 56 88 C 36 90, 24 82, 22 66 Z" fill="#fbf7ee"/>'
    '<path d="M24 44 L 10 50 L 24 54 Z" fill="#f2b33d"/>'
    '<path d="M26 54 C 24 62, 30 66, 32 60" fill="#e2392f"/>'
    + ojos(36, 36, 42, 4) +
    '<path d="M44 62 C 52 74, 66 74, 72 64" fill="none" stroke-width="3"/>'
    '<path d="M46 88 L 44 96 M 58 88 L 60 96" fill="none" stroke="#e39b2b" stroke-width="4"/>')

D['pajaro'] = g(
    '<path d="M84 46 L 96 38 L 94 54 Z" fill="#3e7cc4"/>'
    '<ellipse cx="50" cy="56" rx="34" ry="28" fill="#5a9fe0"/>'
    '<path d="M28 66 C 40 80, 62 82, 74 70 C 62 72, 40 70, 28 66 Z" fill="#f6e9c8" stroke="none"/>'
    '<path d="M44 50 C 56 44, 70 50, 74 62 C 62 64, 50 60, 44 50 Z" fill="#3e7cc4"/>'
    '<path d="M16 50 L 4 56 L 16 60 Z" fill="#f2a33d"/>'
    + ojos(28, 28, 46, 4.5) +
    '<path d="M44 84 L 42 94 M 56 84 L 58 94" fill="none" stroke="#e39b2b" stroke-width="3.5"/>'
    '<path d="M40 28 C 42 22, 48 22, 50 28" fill="none" stroke-width="3"/>')

D['pez'] = g(
    '<path d="M74 50 L 96 30 L 94 70 Z" fill="#f0812f"/>'
    '<path d="M44 26 C 50 14, 64 18, 64 30 Z" fill="#f0812f"/>'
    '<ellipse cx="46" cy="52" rx="38" ry="26" fill="#f9a14a"/>'
    '<path d="M50 34 C 58 44, 58 60, 50 70 M 62 36 C 68 46, 68 58, 62 68" fill="none" stroke="#e07a2a" stroke-width="2.5"/>'
    + ojos(24, 24, 46, 5) +
    '<path d="M10 58 C 14 60, 18 60, 20 58" fill="none" stroke-width="2.5"/>'
    '<path d="M40 70 C 46 80, 54 80, 56 72 Z" fill="#f0812f"/>'
    '<ellipse cx="36" cy="38" rx="7" ry="3.5" %s/>' % B)

D['tortuga'] = g(
    '<ellipse cx="86" cy="58" rx="11" ry="10" fill="#8cc26a"/>'
    '<ellipse cx="26" cy="80" rx="9" ry="7" fill="#8cc26a"/><ellipse cx="70" cy="80" rx="9" ry="7" fill="#8cc26a"/>'
    '<path d="M10 74 C 10 40, 30 24, 50 24 C 72 24, 88 40, 88 74 Z" fill="#4f8a3a"/>'
    '<path d="M36 42 L 50 34 L 64 42 L 62 58 L 38 58 Z" fill="#8cc26a" stroke-width="2.5"/>'
    '<path d="M38 58 L 26 72 M 62 58 L 74 72 M 36 42 L 20 50 M 64 42 L 80 50 M 50 34 L 50 25" fill="none" stroke-width="2.5"/>'
    '<path d="M6 74 L 92 74" fill="none" stroke-width="4"/>'
    '<circle cx="89" cy="55" r="2.5" fill="%s" stroke="none"/>' % T)

D['rana'] = g(
    '<circle cx="30" cy="30" r="15" fill="#69b350"/><circle cx="70" cy="30" r="15" fill="#69b350"/>'
    '<path d="M50 32 C 82 32, 94 56, 88 70 C 82 86, 64 90, 50 90 C 36 90, 18 86, 12 70 C 6 56, 18 32, 50 32 Z" fill="#69b350"/>'
    '<circle cx="30" cy="29" r="9" fill="#fff"/><circle cx="70" cy="29" r="9" fill="#fff"/>'
    '<circle cx="31" cy="30" r="4.5" fill="%s" stroke="none"/><circle cx="69" cy="30" r="4.5" fill="%s" stroke="none"/>' % (T, T) +
    '<path d="M26 64 C 36 76, 64 76, 74 64" fill="none" stroke-width="3.5"/>'
    + mejillas(20, 80, 60) +
    '<circle cx="45" cy="50" r="1.8" fill="%s" stroke="none"/><circle cx="55" cy="50" r="1.8" fill="%s" stroke="none"/>' % (T, T))

D['catarina'] = g(
    '<path d="M38 22 L 30 8 M 62 22 L 70 8" fill="none" stroke-width="3"/>'
    '<circle cx="30" cy="8" r="3" fill="%s"/><circle cx="70" cy="8" r="3" fill="%s"/>'
    '<ellipse cx="50" cy="28" rx="18" ry="14" fill="#3a2a1f"/>'
    '<circle cx="50" cy="58" r="36" fill="#e2392f"/>'
    '<path d="M50 22 L 50 94" fill="none"/>'
    '<g fill="%s" stroke="none"><circle cx="32" cy="46" r="7"/><circle cx="68" cy="46" r="7"/>'
    '<circle cx="28" cy="70" r="6"/><circle cx="72" cy="70" r="6"/><circle cx="42" cy="84" r="4.5"/><circle cx="58" cy="84" r="4.5"/></g>'
    '<circle cx="42" cy="26" r="3" fill="#fff" stroke="none"/><circle cx="58" cy="26" r="3" fill="#fff" stroke="none"/>'
    '<ellipse cx="34" cy="34" rx="8" ry="4" transform="rotate(-30 34 34)" %s/>' % (T, T, T, B))

D['abeja'] = g(
    '<ellipse cx="40" cy="30" rx="14" ry="18" transform="rotate(-25 40 30)" fill="#dff1fb"/>'
    '<ellipse cx="62" cy="28" rx="14" ry="18" transform="rotate(20 62 28)" fill="#dff1fb"/>'
    '<path d="M88 60 L 98 62 L 88 66 Z" fill="%s"/>'
    '<ellipse cx="54" cy="62" rx="36" ry="25" fill="#f6c933"/>'
    '<path d="M44 38 C 38 50, 38 74, 44 86 M 62 38 C 56 50, 56 74, 62 86 M 78 44 C 74 54, 74 70, 78 80" fill="none" stroke="%s" stroke-width="8"/>'
    '<ellipse cx="54" cy="62" rx="36" ry="25" fill="none"/>'
    '<circle cx="26" cy="56" r="4" fill="%s" stroke="none"/>'
    '<path d="M22 68 C 26 72, 30 72, 32 68" fill="none" stroke-width="2.5"/>'
    '<path d="M24 42 C 20 30, 12 28, 10 30 M 30 40 C 30 28, 26 22, 22 22" fill="none" stroke-width="2.5"/>' % (T, T, T))

D['caracol'] = g(
    '<path d="M8 84 C 8 74, 18 72, 30 72 L 86 72 C 92 72, 94 84, 86 84 Z" fill="#e9c79b"/>'
    '<path d="M22 72 C 20 60, 16 48, 14 40 M 28 72 C 28 58, 28 46, 28 38" fill="none" stroke-width="3"/>'
    '<circle cx="14" cy="38" r="4" fill="%s"/><circle cx="28" cy="36" r="4" fill="%s"/>'
    '<circle cx="60" cy="50" r="28" fill="#d9874a"/>'
    '<path d="M60 50 C 60 44, 68 44, 68 50 C 68 58, 54 60, 52 50 C 50 38, 72 36, 76 50 C 80 66, 52 72, 44 56 C 38 42, 50 26, 66 26" fill="none" stroke-width="3"/>'
    '<circle cx="22" cy="78" r="2" fill="%s" stroke="none"/>' % (T, T, T))

# ---------------------------------------------------------------- naturaleza


def petalos(n, cx, cy, d, rx, ry, color, ancho=3):
    s = ''
    for i in range(n):
        a = 360.0 * i / n
        s += ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" transform="rotate(%s %s %s)" fill="%s"/>'
              % (cx, cy - d, rx, ry, a, cx, cy, color))
    return s


D['flor'] = g(petalos(5, 50, 50, 22, 17, 22, '#f08fb0') +
              '<circle cx="50" cy="50" r="14" fill="#f6c933"/>'
              '<circle cx="45" cy="45" r="4" %s/>' % B)

D['girasol'] = g(petalos(14, 50, 50, 28, 7, 16, '#f6c933', 2.5) +
                 '<circle cx="50" cy="50" r="20" fill="#7a4a26"/>'
                 '<g fill="#5a3418" stroke="none"><circle cx="44" cy="44" r="2"/><circle cx="54" cy="42" r="2"/>'
                 '<circle cx="58" cy="52" r="2"/><circle cx="48" cy="56" r="2"/><circle cx="40" cy="52" r="2"/><circle cx="52" cy="60" r="2"/></g>')

D['rosa'] = g(
    '<path d="M50 60 L 50 96" fill="none" stroke="#4f8a3a" stroke-width="4"/>'
    + hoja(50, 80, -30, 1.0) + hoja(50, 74, 210, 0.9) +
    '<path d="M50 66 C 26 66, 18 46, 24 30 C 32 34, 38 34, 42 26 C 46 32, 54 32, 58 26 '
    'C 62 34, 68 34, 76 30 C 82 46, 74 66, 50 66 Z" fill="#d8344a"/>'
    '<path d="M38 40 C 38 52, 62 52, 62 40 C 62 32, 50 30, 46 36 C 44 42, 56 44, 54 38" fill="none" stroke-width="3"/>'
    '<path d="M28 44 C 32 58, 46 62, 50 62 C 56 62, 68 58, 72 44" fill="none" stroke-width="2.5"/>')

D['tulipan'] = g(
    '<path d="M50 56 L 50 96" fill="none" stroke="#4f8a3a" stroke-width="4"/>'
    '<path d="M50 94 C 36 86, 28 72, 30 60 C 40 66, 48 78, 50 94 Z" fill="#6aa84f"/>'
    '<path d="M50 94 C 64 86, 72 72, 70 60 C 60 66, 52 78, 50 94 Z" fill="#6aa84f"/>'
    '<path d="M50 62 C 30 62, 26 40, 28 18 L 40 30 L 50 12 L 60 30 L 72 18 C 74 40, 70 62, 50 62 Z" fill="#ef6a3a"/>'
    '<path d="M50 14 C 44 30, 44 50, 50 62" fill="none" stroke-width="2.5"/>'
    '<ellipse cx="36" cy="40" rx="3.5" ry="9" %s/>' % B)

D['cactus'] = g(
    '<path d="M38 72 L 38 30 C 38 16, 62 16, 62 30 L 62 72 Z" fill="#5fa24a"/>'
    '<path d="M38 50 L 26 50 C 20 50, 18 46, 18 40 L 18 32 C 18 26, 26 26, 26 32 L 26 42 L 38 42 Z" fill="#5fa24a"/>'
    '<path d="M62 56 L 74 56 C 80 56, 82 52, 82 46 L 82 36 C 82 30, 74 30, 74 36 L 74 48 L 62 48 Z" fill="#5fa24a"/>'
    '<path d="M50 24 L 50 68" fill="none" stroke="#3f7a32" stroke-width="2.5"/>'
    '<circle cx="50" cy="16" r="5" fill="#f08fb0" stroke-width="2.5"/>'
    '<path d="M28 70 L 72 70 L 66 94 L 34 94 Z" fill="#cf7046"/>'
    '<path d="M24 66 L 76 66 L 76 74 L 24 74 Z" fill="#e0855a"/>')

D['arbol'] = g(
    '<path d="M42 96 L 44 60 L 56 60 L 58 96 Z" fill="#8a5a36"/>'
    '<path d="M50 6 C 68 6, 72 18, 70 24 C 84 26, 90 40, 84 50 C 92 58, 86 74, 72 72 '
    'C 66 80, 52 80, 48 74 C 36 80, 18 76, 18 64 C 8 58, 10 42, 22 38 C 18 24, 32 14, 40 18 C 42 10, 46 6, 50 6 Z" fill="#5fa24a"/>'
    '<g fill="#e2392f" stroke-width="2"><circle cx="36" cy="40" r="4.5"/><circle cx="62" cy="32" r="4.5"/>'
    '<circle cx="70" cy="56" r="4.5"/><circle cx="44" cy="62" r="4.5"/></g>'
    '<ellipse cx="38" cy="26" rx="8" ry="4" %s/>' % B)

_r = ''
for i in range(12):
    _r += '<path d="M50 6 L 50 16" transform="rotate(%s 50 50)" fill="none" stroke="#f2a33d" stroke-width="5"/>' % (i * 30)
D['sol'] = g(_r + '<circle cx="50" cy="50" r="26" fill="#f6c933"/>'
             + ojos(41, 59, 46, 3.5) + mejillas(34, 66, 56) +
             '<path d="M42 58 C 46 63, 54 63, 58 58" fill="none" stroke-width="3"/>')

D['luna'] = g(
    '<path d="M62 8 C 34 12, 18 34, 20 56 C 22 80, 44 94, 66 92 C 78 90, 86 84, 90 78 '
    'C 64 82, 44 64, 44 42 C 44 26, 52 14, 62 8 Z" fill="#f7df7a"/>'
    '<circle cx="34" cy="56" r="4" fill="#e6c65c" stroke="none"/><circle cx="48" cy="78" r="3" fill="#e6c65c" stroke="none"/>'
    '<circle cx="30" cy="40" r="2.5" fill="#e6c65c" stroke="none"/>')

D['estrella'] = g(
    '<path d="M50 6 L 62 34 L 93 37 L 69 57 L 77 88 L 50 72 L 23 88 L 31 57 L 7 37 L 38 34 Z" fill="#f6c933"/>'
    '<ellipse cx="40" cy="40" rx="4" ry="8" transform="rotate(30 40 40)" %s/>' % B)

D['nube'] = g(
    '<path d="M24 76 C 10 76, 6 60, 18 54 C 16 38, 34 32, 42 40 C 46 24, 70 22, 74 40 '
    'C 90 38, 96 56, 86 64 C 92 72, 86 80, 78 76 Z" fill="#fff"/>'
    '<path d="M24 66 C 34 70, 68 70, 82 64" fill="none" stroke="#c9dcef" stroke-width="3"/>')

D['hongo'] = g(
    '<path d="M38 56 C 36 72, 34 84, 38 92 L 62 92 C 66 84, 64 72, 62 56 Z" fill="#f6ead2"/>'
    '<path d="M8 58 C 8 30, 30 12, 50 12 C 70 12, 92 30, 92 58 C 70 64, 30 64, 8 58 Z" fill="#e2392f"/>'
    '<g fill="#fff" stroke="none"><circle cx="30" cy="38" r="7"/><circle cx="56" cy="26" r="6"/>'
    '<circle cx="72" cy="46" r="7"/><circle cx="48" cy="50" r="4"/></g>')


# ---------------------------------------------------------------- cosas
D['globo'] = g(
    '<path d="M50 74 C 46 82, 56 86, 50 98" fill="none" stroke-width="2.5"/>'
    '<path d="M50 74 C 28 70, 16 52, 18 34 C 20 16, 34 6, 50 6 C 66 6, 80 16, 82 34 C 84 52, 72 70, 50 74 Z" fill="#e2392f"/>'
    '<path d="M44 74 L 56 74 L 50 66 Z" fill="#e2392f"/>'
    '<ellipse cx="34" cy="28" rx="6" ry="12" transform="rotate(25 34 28)" %s/>' % B)

D['regalo'] = g(
    '<rect x="14" y="44" width="72" height="48" rx="4" fill="#4a86c8"/>'
    '<rect x="8" y="32" width="84" height="16" rx="4" fill="#5b98da"/>'
    '<rect x="44" y="32" width="12" height="60" fill="#f6c933"/>'
    '<path d="M50 32 C 36 30, 24 20, 30 12 C 36 6, 46 20, 50 32 Z M50 32 C 64 30, 76 20, 70 12 C 64 6, 54 20, 50 32 Z" fill="#f6c933"/>')

D['campana'] = g(
    '<path d="M50 10 L 50 18" fill="none" stroke-width="4"/>'
    '<path d="M50 16 C 30 16, 26 34, 26 50 C 26 62, 20 70, 12 76 L 88 76 C 80 70, 74 62, 74 50 C 74 34, 70 16, 50 16 Z" fill="#f2b33d"/>'
    '<circle cx="50" cy="84" r="8" fill="#c98320"/>'
    '<path d="M12 76 L 88 76" fill="none" stroke-width="4"/>'
    '<ellipse cx="38" cy="42" rx="4" ry="12" %s/>' % B)

D['casa'] = g(
    '<rect x="20" y="46" width="60" height="46" fill="#f6e3bd"/>'
    '<path d="M8 50 L 50 12 L 92 50 Z" fill="#d8573a"/>'
    '<rect x="64" y="16" width="10" height="18" fill="#a8452e"/>'
    '<rect x="42" y="64" width="16" height="28" rx="2" fill="#8a5a36"/>'
    '<rect x="26" y="56" width="12" height="12" fill="#bfe0f2"/><rect x="62" y="56" width="12" height="12" fill="#bfe0f2"/>'
    '<circle cx="54" cy="79" r="1.8" fill="%s" stroke="none"/>' % T)

D['corazon'] = g(
    '<path d="M50 88 C 30 74, 8 58, 10 36 C 12 20, 34 14, 50 32 C 66 14, 88 20, 90 36 C 92 58, 70 74, 50 88 Z" fill="#e2394a"/>'
    '<ellipse cx="28" cy="36" rx="5" ry="9" transform="rotate(30 28 36)" %s/>' % B)

D['taza'] = g(
    '<path d="M70 50 C 86 48, 88 70, 70 72" fill="none" stroke-width="6"/>'
    '<path d="M70 50 C 86 48, 88 70, 70 72" fill="none" stroke="#e8f1f8" stroke-width="2"/>'
    '<path d="M18 40 L 74 40 L 68 84 C 66 90, 26 90, 24 84 Z" fill="#e8f1f8"/>'
    '<ellipse cx="46" cy="40" rx="28" ry="6" fill="#7a4a26"/>'
    '<path d="M10 92 L 82 92" fill="none" stroke-width="4"/>'
    '<path d="M36 30 C 30 22, 42 18, 36 8 M 52 30 C 46 22, 58 18, 52 8" fill="none" stroke="#b8a88f" stroke-width="3"/>'
    '<path d="M28 56 C 36 60, 56 60, 62 56" fill="none" stroke="#d9534f" stroke-width="3"/>')

D['pastel'] = g(
    '<rect x="14" y="50" width="72" height="40" rx="6" fill="#f6d7a7"/>'
    '<path d="M14 58 C 20 66, 26 58, 32 66 C 38 58, 44 66, 50 58 C 56 66, 62 58, 68 66 C 74 58, 80 66, 86 58 L 86 54 C 86 48, 14 48, 14 54 Z" fill="#f08fb0"/>'
    '<path d="M14 74 L 86 74" fill="none" stroke="#e0a05a" stroke-width="3"/>'
    '<rect x="46" y="24" width="8" height="26" rx="2" fill="#5b98da"/>'
    '<path d="M50 6 C 56 14, 56 20, 50 22 C 44 20, 44 14, 50 6 Z" fill="#f6c933"/>')

D['galleta'] = g(
    '<circle cx="50" cy="50" r="38" fill="#d9a35c"/>'
    '<g fill="#5a3418" stroke="none"><circle cx="36" cy="36" r="5"/><circle cx="60" cy="32" r="4"/>'
    '<circle cx="66" cy="56" r="5"/><circle cx="42" cy="62" r="4.5"/><circle cx="54" cy="74" r="3.5"/><circle cx="28" cy="54" r="3"/></g>')

D['dulce'] = g(
    '<path d="M28 50 L 8 34 L 12 50 L 8 66 Z M72 50 L 92 34 L 88 50 L 92 66 Z" fill="#f08fb0"/>'
    '<circle cx="50" cy="50" r="24" fill="#e2394a"/>'
    '<path d="M32 36 C 44 46, 44 56, 34 66 M 50 26 C 62 40, 62 60, 50 74 M 66 34 C 74 44, 74 56, 68 66" fill="none" stroke="#fff" stroke-width="3.5"/>'
    '<circle cx="50" cy="50" r="24" fill="none"/>')

D['pan'] = g(  # concha
    '<path d="M10 72 C 10 40, 30 24, 50 24 C 70 24, 90 40, 90 72 Z" fill="#f2d7a4"/>'
    '<path d="M14 72 C 14 44, 32 30, 50 30 C 68 30, 86 44, 86 72 Z" fill="#c9875a" stroke="none"/>'
    '<path d="M14 72 C 14 44, 32 30, 50 30 C 68 30, 86 44, 86 72" fill="none"/>'
    '<g fill="none" stroke="#f2d7a4" stroke-width="3"><path d="M50 32 L 50 70 M 30 42 C 38 52, 40 62, 40 70 M 70 42 C 62 52, 60 62, 60 70"/>'
    '<path d="M20 56 C 36 50, 64 50, 80 56 M 30 40 C 42 36, 58 36, 70 40"/></g>'
    '<path d="M8 72 L 92 72" fill="none" stroke-width="4"/>')

D['queso'] = g(
    '<path d="M10 70 L 90 70 L 90 44 L 30 22 Z" fill="#f6c933"/>'
    '<path d="M10 70 L 90 44" fill="none" stroke-width="2.5"/>'
    '<path d="M10 70 L 10 84 L 90 84 L 90 70 Z" fill="#e9b52a"/>'
    '<g fill="#d99b1f" stroke="none"><circle cx="34" cy="52" r="5"/><circle cx="56" cy="46" r="4"/><circle cx="70" cy="58" r="3.5"/>'
    '<circle cx="30" cy="78" r="3"/><circle cx="64" cy="78" r="3.5"/></g>')

D['miel'] = g(
    '<path d="M24 34 L 76 34 C 84 40, 86 54, 84 70 C 82 84, 74 92, 50 92 C 26 92, 18 84, 16 70 C 14 54, 16 40, 24 34 Z" fill="#f2a933"/>'
    '<rect x="22" y="20" width="56" height="14" rx="4" fill="#d9534f"/>'
    '<rect x="30" y="50" width="40" height="22" rx="3" fill="#fbf2d9"/>'
    '<path d="M38 61 L 62 61" fill="none" stroke="#c98320" stroke-width="3"/>')

D['llave'] = g(
    '<circle cx="28" cy="50" r="18" fill="#f2b33d"/><circle cx="28" cy="50" r="7" fill="#fbf7ee"/>'
    '<path d="M44 44 L 92 44 L 92 56 L 84 56 L 84 66 L 74 66 L 74 56 L 66 56 L 66 62 L 58 62 L 58 56 L 44 56 Z" fill="#f2b33d"/>')

D['libro'] = g(
    '<path d="M50 24 C 38 16, 20 16, 8 20 L 8 80 C 20 76, 38 76, 50 84 Z" fill="#fbf7ee"/>'
    '<path d="M50 24 C 62 16, 80 16, 92 20 L 92 80 C 80 76, 62 76, 50 84 Z" fill="#fbf7ee"/>'
    '<path d="M4 26 L 4 88 C 20 84, 38 84, 50 90 C 62 84, 80 84, 96 88 L 96 26" fill="none" stroke="#4a86c8" stroke-width="5"/>'
    '<g fill="none" stroke="#b8a88f" stroke-width="2.5"><path d="M16 34 L 42 34 M 16 44 L 42 46 M 16 54 L 42 56 M 58 34 L 84 34 M 58 46 L 84 44 M 58 56 L 84 54"/></g>')

D['sobre'] = g(
    '<rect x="8" y="24" width="84" height="56" rx="4" fill="#fbf2d9"/>'
    '<path d="M8 28 L 50 58 L 92 28" fill="none"/>'
    '<path d="M8 78 L 38 50 M 92 78 L 62 50" fill="none" stroke-width="2.5"/>'
    '<path d="M50 50 C 40 42, 40 34, 46 34 C 48 34, 50 36, 50 38 C 50 36, 52 34, 54 34 C 60 34, 60 42, 50 50 Z" fill="#e2394a" stroke-width="2"/>')

D['sombrero'] = g(
    '<ellipse cx="50" cy="70" rx="46" ry="16" fill="#e9c46a"/>'
    '<path d="M30 68 C 30 40, 36 20, 50 20 C 64 20, 70 40, 70 68 Z" fill="#e9c46a"/>'
    '<path d="M31 56 C 42 60, 58 60, 69 56 L 70 66 C 58 70, 42 70, 30 66 Z" fill="#d9534f"/>'
    '<path d="M12 72 C 30 82, 70 82, 88 72" fill="none" stroke="#c99a3c" stroke-width="3"/>')

D['zapato'] = g(
    '<path d="M10 76 L 10 50 C 10 42, 18 38, 26 40 C 34 42, 38 50, 48 54 C 62 58, 80 58, 88 66 C 92 70, 92 78, 86 80 L 14 80 Z" fill="#a8452e"/>'
    '<path d="M10 80 L 90 80" fill="none" stroke-width="6"/>'
    '<path d="M34 48 L 40 44 M 40 54 L 46 50 M 48 58 L 52 54" fill="none" stroke="#fff" stroke-width="2.5"/>')

D['guitarra'] = g(
    '<g transform="rotate(35 50 50)">'
    '<rect x="45" y="2" width="10" height="46" fill="#7a4a26"/>'
    '<rect x="42" y="-4" width="16" height="10" rx="2" fill="#5a3418"/>'
    '<path d="M50 40 C 36 40, 32 50, 36 58 C 26 62, 26 82, 36 90 C 44 96, 56 96, 64 90 C 74 82, 74 62, 64 58 C 68 50, 64 40, 50 40 Z" fill="#e0904a"/>'
    '<circle cx="50" cy="66" r="7" fill="%s"/>'
    '<rect x="42" y="80" width="16" height="4" fill="#5a3418"/>'
    '<path d="M48 4 L 48 82 M 52 4 L 52 82" fill="none" stroke="#fbf2d9" stroke-width="1"/></g>' % T)

D['telefono'] = g(
    '<path d="M18 50 C 18 40, 82 40, 82 50 L 88 84 C 88 90, 12 90, 12 84 Z" fill="#d9534f"/>'
    '<circle cx="50" cy="68" r="14" fill="#fbf2d9"/><circle cx="50" cy="68" r="4" fill="%s"/>'
    '<path d="M10 36 C 10 18, 90 18, 90 36 L 76 40 L 72 30 C 60 26, 40 26, 28 30 L 24 40 Z" fill="#d9534f"/>' % T)

D['paraguas'] = g(
    '<path d="M50 50 L 50 84 C 50 92, 38 92, 38 84" fill="none" stroke-width="4"/>'
    '<path d="M8 52 C 8 28, 28 12, 50 12 C 72 12, 92 28, 92 52 C 86 46, 78 46, 72 52 C 66 46, 56 46, 50 52 C 44 46, 34 46, 28 52 C 22 46, 14 46, 8 52 Z" fill="#7d4bab"/>'
    '<path d="M50 12 C 40 24, 30 40, 28 52 M 50 12 C 60 24, 70 40, 72 52 M 50 12 L 50 52" fill="none" stroke-width="2.5"/>')

D['coche'] = g(
    '<path d="M8 66 L 8 54 C 8 48, 14 46, 20 44 L 30 28 C 32 24, 36 22, 42 22 L 64 22 C 70 22, 74 26, 76 30 L 84 44 C 90 46, 94 50, 94 56 L 94 66 Z" fill="#e2392f"/>'
    '<path d="M32 44 L 40 30 L 54 30 L 54 44 Z M60 44 L 60 30 L 70 30 L 76 44 Z" fill="#bfe0f2"/>'
    '<circle cx="28" cy="68" r="11" fill="%s"/><circle cx="74" cy="68" r="11" fill="%s"/>'
    '<circle cx="28" cy="68" r="4" fill="#ddd" stroke="none"/><circle cx="74" cy="68" r="4" fill="#ddd" stroke="none"/>'
    '<rect x="86" y="50" width="8" height="6" fill="#f6c933" stroke-width="2"/>' % (T, T))

D['camion'] = g(
    '<rect x="6" y="22" width="88" height="50" rx="8" fill="#f2b33d"/>'
    '<g fill="#bfe0f2"><rect x="14" y="30" width="16" height="16" rx="2"/><rect x="36" y="30" width="16" height="16" rx="2"/>'
    '<rect x="58" y="30" width="16" height="16" rx="2"/><rect x="80" y="30" width="10" height="24" rx="2"/></g>'
    '<path d="M6 58 L 94 58" fill="none" stroke="#d9534f" stroke-width="4"/>'
    '<circle cx="26" cy="74" r="10" fill="%s"/><circle cx="74" cy="74" r="10" fill="%s"/>'
    '<circle cx="26" cy="74" r="3.5" fill="#ddd" stroke="none"/><circle cx="74" cy="74" r="3.5" fill="#ddd" stroke="none"/>' % (T, T))

D['avion'] = g(
    '<path d="M50 44 L 20 30 L 14 34 L 36 52 Z M50 56 L 20 70 L 14 66 L 36 48 Z" fill="#5b98da"/>'
    '<path d="M8 50 C 8 44, 70 42, 86 44 C 96 46, 96 54, 86 56 C 70 58, 8 56, 8 50 Z" fill="#f4f7fa"/>'
    '<path d="M12 50 L 6 34 L 14 34 L 24 46" fill="#5b98da"/>'
    '<g fill="#5b98da" stroke="none"><circle cx="54" cy="49" r="2.5"/><circle cx="64" cy="49" r="2.5"/><circle cx="74" cy="49" r="2.5"/></g>'
    '<path d="M84 46 C 88 46, 90 48, 90 50 L 82 50 Z" fill="#bfe0f2" stroke-width="2"/>')

D['barco'] = g(
    '<path d="M48 12 L 48 66" fill="none" stroke-width="4"/>'
    '<path d="M52 16 L 82 60 L 52 60 Z" fill="#fbf7ee"/>'
    '<path d="M44 24 L 18 60 L 44 60 Z" fill="#f2b33d"/>'
    '<path d="M8 68 L 92 68 L 80 86 L 20 86 Z" fill="#d8573a"/>'
    '<path d="M4 92 C 14 86, 24 98, 34 92 C 44 86, 54 98, 64 92 C 74 86, 84 98, 96 92" fill="none" stroke="#4a86c8" stroke-width="3.5"/>')

D['nota'] = g(
    '<path d="M36 74 L 36 18 L 80 8 L 80 64" fill="none" stroke-width="6"/>'
    '<path d="M36 18 L 80 8 L 80 22 L 36 32 Z" fill="%s"/>'
    '<ellipse cx="26" cy="76" rx="14" ry="10" transform="rotate(-20 26 76)" fill="%s"/>'
    '<ellipse cx="70" cy="66" rx="14" ry="10" transform="rotate(-20 70 66)" fill="%s"/>' % (T, T, T))

D['bomba'] = g(
    '<path d="M66 26 C 70 14, 80 12, 86 16" fill="none" stroke-width="4"/>'
    '<g fill="#f6c933" stroke="#f2812f" stroke-width="2"><path d="M88 14 L 94 6 L 92 16 L 99 18 L 90 20 L 92 28 L 86 22 L 80 26 L 84 18 Z"/></g>'
    '<rect x="56" y="22" width="16" height="12" rx="2" transform="rotate(40 64 28)" fill="#5a5a66"/>'
    '<circle cx="46" cy="58" r="34" fill="#3a3a44"/>'
    '<ellipse cx="34" cy="44" rx="8" ry="12" transform="rotate(35 34 44)" fill="#fff" fill-opacity=".3" stroke="none"/>')

D['bandera'] = g(
    '<path d="M24 92 L 24 8" fill="none" stroke-width="5"/>'
    '<path d="M26 10 L 84 26 L 26 46 Z" fill="#e2392f"/>'
    '<path d="M10 92 L 40 92" fill="none" stroke-width="5"/>')

D['trofeo'] = g(
    '<path d="M28 20 C 10 20, 10 46, 32 46 M 72 20 C 90 20, 90 46, 68 46" fill="none" stroke="#c98320" stroke-width="6"/>'
    '<path d="M26 12 L 74 12 L 72 40 C 70 56, 58 62, 50 62 C 42 62, 30 56, 28 40 Z" fill="#f6c933"/>'
    '<rect x="44" y="60" width="12" height="14" fill="#f2b33d"/>'
    '<rect x="30" y="74" width="40" height="14" rx="3" fill="#8a5a36"/>'
    '<path d="M50 24 L 54 32 L 62 33 L 56 38 L 58 46 L 50 42 L 42 46 L 44 38 L 38 33 L 46 32 Z" fill="#fff" stroke="none" fill-opacity=".8"/>')

D['dado'] = g(
    '<rect x="12" y="12" width="76" height="76" rx="16" fill="#fbf7ee"/>'
    '<g fill="#d9534f" stroke="none"><circle cx="32" cy="32" r="7"/><circle cx="50" cy="50" r="7"/><circle cx="68" cy="68" r="7"/>'
    '<circle cx="68" cy="32" r="7"/><circle cx="32" cy="68" r="7"/></g>')

D['vestido'] = g(
    '<path d="M38 8 L 36 28 L 26 34 L 34 42 L 14 90 C 38 96, 62 96, 86 90 L 66 42 L 74 34 L 64 28 L 62 8 C 56 16, 44 16, 38 8 Z" fill="#4a86c8"/>'
    '<path d="M34 42 L 66 42" fill="none" stroke-width="3"/>'
    '<g fill="#fff" stroke="none"><circle cx="40" cy="62" r="3"/><circle cx="56" cy="58" r="3"/><circle cx="48" cy="76" r="3"/>'
    '<circle cx="64" cy="78" r="3"/><circle cx="30" cy="82" r="3"/></g>')

# ---------------------------------------------------------------- interfaz
D['ui-inicio'] = g(
    '<path d="M12 50 L 50 16 L 88 50" fill="none" stroke="#fff" stroke-width="9"/>'
    '<path d="M24 46 L 24 86 L 42 86 L 42 64 L 58 64 L 58 86 L 76 86 L 76 46" fill="none" stroke="#fff" stroke-width="9"/>', 0)
D['ui-sonido'] = g(
    '<path d="M10 38 L 30 38 L 54 16 L 54 84 L 30 62 L 10 62 Z" fill="#fff" stroke="#fff" stroke-width="5"/>'
    '<path d="M66 34 C 74 42, 74 58, 66 66 M 76 24 C 92 38, 92 62, 76 76" fill="none" stroke="#fff" stroke-width="7"/>', 0)
D['ui-mudo'] = g(
    '<path d="M10 38 L 30 38 L 54 16 L 54 84 L 30 62 L 10 62 Z" fill="#fff" stroke="#fff" stroke-width="5"/>'
    '<path d="M66 36 L 92 64 M 92 36 L 66 64" fill="none" stroke="#fff" stroke-width="8"/>', 0)


def svg(nombre, lado=100, pad=0):
    v = -pad
    w = 100 + 2 * pad
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="%s %s %s %s">%s</svg>'
            % (lado, lado, v, v, w, w, D[nombre]))


# ---------------------------------------------------------------- frutas realistas (para Frutas)
# Sin contorno, con degradados, sombra y brillo, parecidas a los emojis del iPad.
def _rg(id_, c1, c2, c3, cx=38, cy=34):
    return ('<radialGradient id="%s" cx="%s%%" cy="%s%%" r="75%%">'
            '<stop offset="0" stop-color="%s"/><stop offset=".55" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient>'
            % (id_, cx, cy, c1, c2, c3))


_SOMBRA = '<ellipse cx="50" cy="93" rx="30" ry="4.5" fill="#000" fill-opacity=".18"/>'
_HOJA_R = ('<linearGradient id="hj" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9ed36a"/>'
           '<stop offset="1" stop-color="#3f8a2e"/></linearGradient>')


def _hoja_r(x, y, ang, s=1.0):
    return ('<path transform="translate(%s %s) rotate(%s) scale(%s)" d="M0 0 C 6 -13, 22 -15, 28 -10 C 21 0, 9 4, 0 0 Z" fill="url(#hj)"/>'
            '<path transform="translate(%s %s) rotate(%s) scale(%s)" d="M2 -1 C 9 -5, 15 -7, 22 -9" fill="none" stroke="#2f6b22" stroke-width="1.2" stroke-opacity=".6"/>'
            % (x, y, ang, s, x, y, ang, s))


def _brillo(cx, cy, rx, ry, rot=0, op=.75):
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" transform="rotate(%s %s %s)" fill="url(#br)"/>' % (cx, cy, rx, ry, rot, cx, cy)
            ).replace('url(#br)', 'url(#br)') + ''


_BR = ('<radialGradient id="br"><stop offset="0" stop-color="#fff" stop-opacity=".9"/>'
       '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')

D['r-manzana'] = ('<defs>' + _rg('m', '#ff8a7a', '#e0261c', '#8e0f0c') + _HOJA_R + _BR + '</defs>' + _SOMBRA +
    '<path d="M50 30 C 38 19, 12 23, 12 51 C 12 76, 31 94, 44 91 C 47 90, 53 90, 56 91 C 69 94, 88 76, 88 51 C 88 23, 62 19, 50 30 Z" fill="url(#m)"/>'
    '<path d="M44 29 C 47 33, 53 33, 56 29" fill="none" stroke="#7a0e0a" stroke-width="2" stroke-opacity=".5"/>'
    '<path d="M50 31 C 50 22, 52 15, 57 9" fill="none" stroke="#6b4423" stroke-width="4" stroke-linecap="round"/>'
    + _hoja_r(54, 21, -22, 1.0) + _brillo(30, 46, 7, 14, 20))

D['r-naranja'] = ('<defs>' + _rg('n', '#ffd08a', '#f7941d', '#b85a06') + _HOJA_R + _BR +
    '<pattern id="pn" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r=".8" fill="#a54f05" fill-opacity=".25"/></pattern></defs>'
    + _SOMBRA + '<circle cx="50" cy="55" r="37" fill="url(#n)"/><circle cx="50" cy="55" r="37" fill="url(#pn)"/>'
    '<circle cx="50" cy="20" r="3.2" fill="#6f8f2a"/>' + _hoja_r(52, 19, -35, 0.95) + _brillo(35, 42, 8, 13, 35))

D['r-limon'] = ('<defs>' + _rg('l', '#fff7b0', '#f7d826', '#b99a0a') + _BR + '</defs>' + _SOMBRA +
    '<path d="M12 58 C 8 54, 10 47, 16 46 C 20 30, 38 20, 56 20 C 64 15, 72 15, 77 20 C 82 18, 90 22, 87 29 '
    'C 93 46, 82 70, 62 79 C 52 84, 38 85, 28 79 C 22 82, 13 78, 12 72 C 9 67, 10 61, 12 58 Z" fill="url(#l)"/>'
    + _brillo(38, 42, 15, 6, -30))

D['r-pera'] = ('<defs>' + _rg('p', '#e9f59a', '#a8c93a', '#5f7f14') + _HOJA_R + _BR + '</defs>' + _SOMBRA +
    '<path d="M50 18 C 40 18, 38 30, 38 40 C 38 48, 21 54, 21 70 C 21 86, 36 93, 50 93 C 64 93, 79 86, 79 70 C 79 54, 62 48, 62 40 C 62 30, 60 18, 50 18 Z" fill="url(#p)"/>'
    '<ellipse cx="64" cy="74" rx="11" ry="9" fill="#d9773a" fill-opacity=".25"/>'
    '<path d="M50 19 C 50 13, 52 9, 57 5" fill="none" stroke="#6b4423" stroke-width="3.5" stroke-linecap="round"/>'
    + _hoja_r(52, 14, -15, 0.85) + _brillo(34, 66, 6, 13, 15))

_ur = ''
for (x, y) in [(30, 37), (50, 34), (70, 37), (40, 54), (60, 54), (30, 54), (70, 54), (50, 72), (40, 70), (60, 70), (50, 86)][:0]:
    pass
for (x, y) in [(30, 38), (50, 35), (70, 38), (40, 54), (60, 54), (50, 71), (32, 56), (68, 56), (50, 54), (42, 85), (58, 85)][:0]:
    pass
for (x, y) in [(31, 38), (50, 35), (69, 38), (40, 55), (60, 55), (50, 73), (30, 56), (70, 56)]:
    _ur += '<circle cx="%s" cy="%s" r="11.5" fill="url(#u)"/>' % (x, y)
    _ur += '<ellipse cx="%s" cy="%s" rx="3.5" ry="2.5" fill="#fff" fill-opacity=".7"/>' % (x - 4, y - 5)
D['r-uva'] = ('<defs>' + _rg('u', '#c79bf0', '#7d3fb8', '#3d1466', 35, 30) + _HOJA_R + '</defs>'
              + '<ellipse cx="50" cy="91" rx="22" ry="4" fill="#000" fill-opacity=".18"/>' +
              '<path d="M50 26 C 50 17, 54 11, 60 7" fill="none" stroke="#6b4423" stroke-width="4" stroke-linecap="round"/>'
              + _hoja_r(52, 19, -12, 1.0) + _ur)

D['r-sandia'] = ('<defs>' + _rg('s', '#ff8f8f', '#f0393f', '#b81d24', 50, 10) +
    '<linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fcf5a"/><stop offset="1" stop-color="#2d6e22"/></linearGradient></defs>'
    + _SOMBRA + '<g transform="rotate(-12 50 55)">'
    '<path d="M6 36 A44 44 0 0 0 94 36 Z" fill="url(#cs)"/>'
    '<path d="M13 36 A37 37 0 0 0 87 36 Z" fill="#eaf7cf"/>'
    '<path d="M17 36 A33 33 0 0 0 83 36 Z" fill="url(#s)"/>'
    '<g fill="#2a1a12"><ellipse cx="34" cy="48" rx="2.2" ry="3.6" transform="rotate(-20 34 48)"/><ellipse cx="50" cy="54" rx="2.2" ry="3.6"/>'
    '<ellipse cx="66" cy="48" rx="2.2" ry="3.6" transform="rotate(20 66 48)"/><ellipse cx="42" cy="62" rx="2.2" ry="3.6"/><ellipse cx="58" cy="62" rx="2.2" ry="3.6"/></g>'
    '<path d="M20 38 L 80 38" stroke="#fff" stroke-opacity=".45" stroke-width="2.5" stroke-linecap="round"/></g>')

# frijol realista: marca de la Lotería
D['r-frijol'] = ('<defs>' + _rg('fr', '#d89a6a', '#8a4521', '#41190a', 36, 30) + _BR + '</defs>'
    '<ellipse cx="52" cy="84" rx="32" ry="5" fill="#000" fill-opacity=".2"/>'
    '<path d="M14 50 C 10 28, 38 14, 58 20 C 76 25, 92 36, 88 56 C 85 74, 64 84, 46 79 '
    'C 37 76, 40 65, 31 65 C 22 65, 16 61, 14 50 Z" fill="url(#fr)"/>'
    '<ellipse cx="34" cy="61" rx="6" ry="2.6" transform="rotate(10 34 61)" fill="#f3e3cf" fill-opacity=".85"/>'
    + _brillo(44, 32, 16, 6, -12))
