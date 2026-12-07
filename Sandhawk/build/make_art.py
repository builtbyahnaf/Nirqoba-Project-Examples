"""Author the Sandhawk aircraft sprites as pixel grids.

Run from the project root:

    python build/make_art.py

It writes build/preview_*.png and src/art.nrqba. Every sprite is a grid of
palette characters; the game bakes each grid into a Canvas once at startup and
never touches these tables again.
"""

from PIL import Image

PALETTE = {
    '.': None,
    'k': (42, 38, 34, 255),
    'c': (232, 217, 184, 255),
    'h': (246, 235, 210, 255),
    's': (195, 177, 142, 255),
    'r': (168, 67, 47, 255),
    'd': (122, 46, 32, 255),
    'b': (201, 162, 74, 255),
    'B': (142, 108, 46, 255),
    'g': (110, 142, 150, 255),
    'G': (169, 195, 198, 255),
    'p': (107, 74, 47, 255),
    'P': (217, 165, 116, 255),
    'x': (51, 47, 42, 255),
    'e': (90, 83, 74, 255),
    'o': (122, 126, 82, 255),
    'O': (94, 98, 62, 255),
    'n': (166, 172, 116, 255),
    'm': (74, 74, 68, 255),
    'M': (98, 98, 90, 255),
    'u': (130, 42, 38, 255),
    'U': (92, 28, 26, 255),
}


class Grid:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.g = [['.' for _ in range(w)] for _ in range(h)]

    def px(self, x, y, ch):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = ch

    def rect(self, x0, y0, x1, y1, ch):
        for y in range(y0, y1 + 1):
            self.hline(x0, x1, y, ch)

    def outline(self, x0, y0, x1, y1, ch):
        self.hline(x0, x1, y0, ch)
        self.hline(x0, x1, y1, ch)
        self.vline(x0, y0, y1, ch)
        self.vline(x1, y0, y1, ch)

    def hline(self, x0, x1, y, ch):
        for x in range(x0, x1 + 1):
            self.px(x, y, ch)

    def vline(self, x, y0, y1, ch):
        for y in range(y0, y1 + 1):
            self.px(x, y, ch)

    def rows(self):
        return [''.join(r) for r in self.g]

    def image(self, zoom=4):
        img = Image.new('RGBA', (self.w, self.h), (0, 0, 0, 0))
        p = img.load()
        for y in range(self.h):
            for x in range(self.w):
                col = PALETTE[self.g[y][x]]
                if col is not None:
                    p[x, y] = col
        return img.resize((self.w * zoom, self.h * zoom), Image.NEAREST)


def player(pose=0):
    """Cream and rust biplane, side view, nose to the right."""
    g = Grid(88, 48)

    # rear fuselage taper
    g.rect(14, 21, 24, 29, 'c')
    g.outline(14, 21, 24, 29, 'k')
    g.hline(15, 23, 22, 'h')
    g.hline(15, 23, 28, 's')

    # tail fin
    g.rect(15, 8, 23, 21, 'r')
    g.outline(15, 8, 23, 21, 'k')
    g.rect(18, 12, 23, 18, 'h')
    g.outline(18, 12, 23, 18, 'r')
    g.px(16, 9, 'd')
    g.px(16, 10, 'd')

    # horizontal stabilizer
    g.rect(7, 23, 27, 27, 'c')
    g.outline(7, 23, 27, 27, 'k')
    g.hline(9, 25, 24, 'h')
    g.hline(9, 25, 26, 's')

    # fuselage
    g.rect(20, 19, 70, 31, 'c')
    g.outline(20, 19, 70, 31, 'k')
    g.hline(22, 68, 20, 'h')
    g.hline(22, 68, 30, 's')
    g.hline(26, 66, 28, 's')

    # cockpit
    g.rect(43, 15, 55, 19, 'x')
    g.rect(44, 14, 54, 18, 'x')
    g.hline(42, 56, 19, 'k')
    g.rect(46, 12, 50, 18, 'p')
    g.rect(46, 12, 50, 14, 'P')
    g.hline(46, 50, 12, 'p')
    g.px(47, 15, 'k')
    g.px(49, 15, 'k')
    g.hline(46, 50, 14, 'G')
    g.rect(52, 11, 55, 19, 'g')
    g.vline(52, 11, 19, 'k')
    g.vline(55, 11, 19, 'k')
    g.hline(52, 55, 11, 'k')
    g.vline(53, 12, 18, 'G')

    # upper wing
    g.rect(32, 5, 67, 11, 'c')
    g.outline(32, 5, 67, 11, 'k')
    g.hline(34, 65, 6, 'h')
    g.hline(34, 65, 10, 's')
    g.rect(65, 6, 67, 10, 'r')
    g.vline(66, 6, 10, 'd')
    g.rect(32, 6, 34, 10, 'r')

    # lower wing
    g.rect(30, 33, 65, 39, 'c')
    g.outline(30, 33, 65, 39, 'k')
    g.hline(32, 63, 34, 'h')
    g.hline(32, 63, 38, 's')
    g.rect(62, 34, 65, 38, 'r')
    g.vline(63, 34, 38, 'd')
    g.rect(30, 34, 32, 38, 'r')

    # interplane struts
    g.vline(37, 11, 34, 'x')
    g.vline(38, 11, 34, 'e')
    g.vline(58, 11, 34, 'x')
    g.vline(59, 11, 34, 'e')

    # cowling
    g.rect(69, 18, 81, 32, 'r')
    g.outline(69, 18, 81, 32, 'k')
    g.hline(71, 79, 19, 'h')
    g.vline(70, 20, 31, 'd')
    g.vline(80, 20, 31, 'b')
    g.vline(81, 21, 30, 'B')
    g.vline(82, 23, 28, 'd')

    # roundel
    g.rect(28, 22, 36, 29, 'k')
    g.rect(29, 23, 35, 28, 'b')
    g.rect(30, 24, 34, 27, 'd')
    g.rect(31, 25, 33, 26, 'h')

    # exhaust stacks
    g.hline(59, 66, 22, 'e')
    g.hline(59, 66, 23, 'x')
    for x in range(59, 67, 2):
        g.px(x, 21, 'e')

    # forward machine gun
    g.hline(71, 85, 16, 'x')
    g.hline(72, 84, 17, 'e')
    g.hline(72, 84, 18, 'k')
    g.px(86, 16, 'b')
    g.px(85, 15, 'e')
    g.vline(72, 16, 20, 'e')

    # landing gear
    g.vline(45, 39, 42, 'x')
    g.vline(54, 39, 42, 'x')
    g.rect(43, 41, 56, 46, 'k')
    g.rect(44, 42, 55, 45, 'x')
    g.hline(47, 52, 43, 'e')
    g.hline(47, 52, 44, 'e')
    g.rect(48, 42, 51, 45, 'b')
    g.vline(49, 42, 45, 'B')

    # tail skid and antenna
    g.px(21, 32, 'x')
    g.px(20, 33, 'x')
    g.vline(27, 13, 18, 'e')
    g.px(28, 13, 'e')

    if pose != 0:
        g = pitch(g, pose)

    return g


def pitch(g, pose):
    """Shear the sprite vertically so the nose leads a climb or a dive."""
    out = Grid(g.w, g.h)
    pivot = 46.0
    k = -0.10 if pose > 0 else 0.10
    for y in range(g.h):
        for x in range(g.w):
            dy = int(round((x - pivot) * k))
            out.px(x, y + dy, g.g[y][x])
    return out


def scout():
    """Small gunmetal biplane, side view, nose to the left."""
    g = Grid(74, 42)

    # wings first so the fuselage sits over their roots
    g.rect(14, 7, 58, 12, 'c')
    g.outline(14, 7, 58, 12, 'k')
    g.hline(16, 56, 8, 'h')
    g.hline(16, 56, 11, 's')
    g.rect(14, 8, 17, 11, 'r')
    g.rect(55, 8, 58, 11, 'r')
    g.rect(12, 28, 56, 33, 'c')
    g.outline(12, 28, 56, 33, 'k')
    g.hline(14, 54, 29, 'h')
    g.hline(14, 54, 32, 's')
    g.rect(12, 29, 15, 32, 'r')
    g.rect(53, 29, 56, 32, 'r')

    # stabilizer behind the fuselage
    g.rect(50, 21, 68, 26, 'c')
    g.outline(50, 21, 68, 26, 'k')
    g.hline(52, 66, 22, 'h')
    g.hline(52, 66, 25, 's')

    # fuselage
    g.rect(8, 16, 60, 27, 'm')
    g.outline(8, 16, 60, 27, 'k')
    g.hline(10, 58, 17, 'M')
    g.hline(10, 58, 26, 'k')
    g.hline(14, 56, 24, 's')
    g.hline(12, 56, 21, 'c')
    g.hline(12, 56, 22, 'c')

    # tail fin above the rear fuselage
    g.rect(52, 9, 61, 19, 'r')
    g.outline(52, 9, 61, 19, 'k')
    g.rect(55, 12, 60, 17, 'h')
    g.outline(55, 12, 60, 17, 'r')

    # cowling
    g.rect(1, 15, 9, 28, 'r')
    g.outline(1, 15, 9, 28, 'k')
    g.vline(8, 17, 26, 'b')
    g.hline(3, 7, 16, 'h')
    g.vline(2, 17, 26, 'd')

    # cockpit and pilot
    g.rect(24, 11, 37, 17, 'x')
    g.hline(23, 38, 17, 'k')
    g.rect(26, 10, 34, 16, 'p')
    g.rect(27, 10, 33, 11, 'P')
    g.hline(27, 33, 12, 'G')
    g.rect(36, 8, 39, 16, 'g')
    g.vline(39, 8, 16, 'k')
    g.vline(37, 9, 15, 'G')

    # struts
    g.vline(22, 12, 29, 'x')
    g.vline(23, 12, 29, 'e')
    g.vline(46, 12, 29, 'x')
    g.vline(47, 12, 29, 'e')

    # wing gun
    g.hline(2, 18, 18, 'x')
    g.hline(3, 17, 19, 'e')
    g.px(0, 17, 'b')

    # exhaust
    g.hline(10, 18, 14, 'e')
    g.hline(10, 18, 15, 'x')

    # landing gear
    g.vline(31, 28, 33, 'x')
    g.rect(28, 34, 37, 39, 'k')
    g.rect(29, 35, 36, 38, 'x')
    g.rect(31, 35, 34, 38, 'b')

    # roundel
    g.rect(41, 18, 47, 24, 'k')
    g.rect(42, 19, 46, 23, 'b')
    g.rect(43, 20, 45, 22, 'd')
    return g


def ace():
    """Crimson triplane with a streaming scarf, nose to the left."""
    g = Grid(86, 48)

    # wings
    for wy in (6, 19, 33):
        g.rect(14, wy, 62, wy + 5, 'c')
        g.outline(14, wy, 62, wy + 5, 'k')
        g.hline(16, 60, wy + 1, 'h')
        g.hline(16, 60, wy + 4, 's')
        g.rect(14, wy + 1, 17, wy + 4, 'r')
        g.rect(59, wy + 1, 62, wy + 4, 'r')

    # stabilizer behind the fuselage
    g.rect(56, 23, 76, 28, 'c')
    g.outline(56, 23, 76, 28, 'k')
    g.hline(58, 74, 24, 'h')
    g.hline(58, 74, 27, 's')

    # fuselage
    g.rect(10, 18, 66, 29, 'u')
    g.outline(10, 18, 66, 29, 'k')
    g.hline(12, 64, 19, 'h')
    g.hline(12, 64, 28, 'U')
    g.hline(16, 62, 26, 'd')
    g.hline(14, 62, 23, 'c')
    g.hline(14, 62, 24, 'c')

    # tail fin
    g.rect(58, 9, 68, 22, 'u')
    g.outline(58, 9, 68, 22, 'k')
    g.rect(61, 12, 67, 20, 'h')
    g.outline(61, 12, 67, 20, 'u')

    # cowling
    g.rect(2, 17, 10, 30, 'm')
    g.outline(2, 17, 10, 30, 'k')
    g.vline(9, 19, 28, 'b')
    g.hline(4, 8, 18, 'M')

    # cockpit
    g.rect(28, 12, 41, 19, 'x')
    g.rect(30, 11, 38, 18, 'p')
    g.rect(31, 11, 37, 12, 'P')
    g.hline(31, 37, 13, 'G')
    g.rect(40, 9, 43, 18, 'g')
    g.vline(43, 9, 18, 'k')
    g.vline(41, 10, 17, 'G')

    # struts
    for sx in (22, 31, 48):
        g.vline(sx, 11, 34, 'x')
        g.vline(sx + 1, 11, 34, 'e')

    # scarf streaming back
    g.hline(24, 30, 20, 'h')
    g.hline(19, 25, 21, 'h')
    g.hline(15, 20, 22, 'h')
    g.hline(12, 17, 23, 's')
    g.px(11, 24, 's')

    # wing guns
    g.hline(3, 22, 13, 'x')
    g.hline(4, 21, 14, 'e')
    g.px(1, 12, 'b')

    # wheel
    g.vline(38, 37, 41, 'x')
    g.rect(35, 41, 44, 46, 'k')
    g.rect(36, 42, 43, 45, 'x')
    g.rect(38, 42, 41, 45, 'b')
    return g


def bomber():
    """Olive twin-engine high-wing bomber, nose to the left."""
    g = Grid(118, 58)

    # wing above the fuselage
    g.rect(30, 12, 98, 19, 'o')
    g.outline(30, 12, 98, 19, 'k')
    g.hline(32, 96, 13, 'n')
    g.hline(32, 96, 18, 'O')
    g.rect(30, 13, 34, 18, 'r')
    g.rect(94, 13, 98, 18, 'r')

    # stabilizer behind the fuselage
    g.rect(92, 24, 114, 30, 'o')
    g.outline(92, 24, 114, 30, 'k')
    g.hline(94, 112, 25, 'n')
    g.hline(94, 112, 29, 'O')

    # fuselage
    g.rect(12, 21, 102, 39, 'o')
    g.outline(12, 21, 102, 39, 'k')
    g.hline(14, 100, 22, 'n')
    g.hline(14, 100, 38, 'O')
    g.hline(18, 98, 34, 'O')
    g.hline(20, 96, 30, 'c')
    g.hline(20, 96, 31, 'c')

    # tail fin
    g.rect(96, 11, 108, 24, 'o')
    g.outline(96, 11, 108, 24, 'k')
    g.rect(99, 14, 106, 22, 'n')
    g.outline(99, 14, 106, 22, 'o')

    # glass nose
    g.rect(4, 23, 13, 35, 'g')
    g.outline(4, 23, 13, 35, 'k')
    g.vline(8, 25, 33, 'G')
    g.hline(5, 12, 29, 'k')
    g.rect(2, 26, 5, 32, 'm')
    g.outline(2, 26, 5, 32, 'k')

    # engine nacelles under the wing
    for ex in (40, 74):
        g.rect(ex, 18, ex + 18, 30, 'm')
        g.outline(ex, 18, ex + 18, 30, 'k')
        g.hline(ex + 2, ex + 16, 19, 'M')
        g.rect(ex, 24, ex + 17, 26, 'x')
        g.rect(ex + 1, 20, ex + 3, 28, 'b')
        g.vline(ex + 16, 20, 28, 'e')

    # cockpit
    g.rect(20, 16, 34, 22, 'x')
    g.rect(22, 15, 32, 21, 'p')
    g.rect(23, 15, 31, 16, 'P')
    g.hline(23, 31, 17, 'G')
    g.rect(32, 13, 35, 21, 'g')
    g.vline(35, 13, 21, 'k')

    # bomb bay and bombs
    g.rect(50, 39, 76, 46, 'k')
    g.rect(52, 40, 74, 45, 'x')
    for bx in (55, 62, 69):
        g.rect(bx, 42, bx + 3, 45, 'e')
        g.px(bx, 45, 'b')

    # dorsal defensive gun
    g.rect(58, 15, 65, 21, 'k')
    g.rect(59, 16, 64, 20, 'm')
    g.hline(46, 59, 17, 'x')
    g.hline(47, 58, 18, 'e')

    # markings: cream panel and rust chevron
    g.rect(82, 26, 91, 33, 'k')
    g.rect(83, 27, 90, 32, 'c')
    g.rect(85, 29, 88, 30, 'r')

    # wheels
    g.rect(60, 49, 68, 55, 'k')
    g.rect(61, 50, 67, 54, 'x')
    g.rect(63, 51, 65, 53, 'b')
    return g


def recolor(g, table):
    """Return a copy of a grid with palette characters remapped."""
    out = Grid(g.w, g.h)
    for y in range(g.h):
        for x in range(g.w):
            ch = g.g[y][x]
            out.g[y][x] = table.get(ch, ch)
    return out


def emit_nrqba(sprites, path):
    out = []
    out.append('// Generated by build/make_art.py. Do not edit by hand.')
    out.append('// Each function builds one alpha sprite from its authored character grid.')
    out.append('')
    out.append('module art;')
    out.append('')
    out.append('import canvas;')
    out.append('import palette;')
    out.append('')
    for name, g in sprites:
        rows = g.rows()
        fn = 'bake_' + name
        out.append('public canvas.Canvas function ' + fn + '() {')
        out.append('    var string[' + str(g.h) + '] rows = [')
        for i, row in enumerate(rows):
            comma = ',' if i < len(rows) - 1 else ''
            out.append('        "' + row + '"' + comma)
        out.append('    ];')
        out.append('    var canvas.Canvas sprite = canvas.Canvas.create(' +
                   str(g.w) + ' as int32, ' + str(g.h) + ' as int32);')
        out.append('    var int y = 0;')
        out.append('    while (y < ' + str(g.h) + ') {')
        out.append('        let string row = rows[y];')
        out.append('        var int x = 0;')
        out.append('        while (x < ' + str(g.w) + ') {')
        out.append('            let int ch = text.code_point_at(row, x);')
        out.append('            let uint32 col = palette.sprite_color(ch);')
        out.append('            let uint32 alpha = (col >> (24 as uint32)) & (255 as uint32);')
        out.append('            if (alpha > (0 as uint32)) {')
        out.append('                sprite.set_pixel(x as int32, y as int32, col);')
        out.append('            }')
        out.append('            x = x + 1;')
        out.append('        }')
        out.append('        y = y + 1;')
        out.append('    }')
        out.append('    return sprite;')
        out.append('}')
        out.append('')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print('wrote', path, 'with', len(sprites), 'sprites')


if __name__ == '__main__':
    sprites = [
        ('player_level', player(0)),
        ('player_climb', player(1)),
        ('player_dive', player(2)),
        ('scout', scout()),
        ('ace', ace()),
        ('bomber', bomber()),
    ]
    # The escort fighters are olive drab with dark red markings so they read as
    # hostiles at a glance and never blur into the cream player aircraft.
    hostile = {'c': 'o', 'h': 'n', 's': 'O', 'r': 'u', 'd': 'U', 'b': 'M', 'B': 'm'}
    sprites = [
        ('player_level', player(0)),
        ('player_climb', player(1)),
        ('player_dive', player(2)),
        ('scout', recolor(scout(), hostile)),
        ('ace', ace()),
        ('bomber', bomber()),
    ]
    for name, g in sprites:
        g.image(4).save('build/preview_' + name + '.png')
    emit_nrqba(sprites, 'src/art.nrqba')
