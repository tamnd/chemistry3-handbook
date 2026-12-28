"""T6, Chapter 9, section 1. Bead, lump, pore, metal: four pictures, each much nearer than the one before."""

# names
import math

from _t6 import FILL, LINE, MARK, mol, page, rect, says, tint, words
from _t6_09 import CLAY, bead, crystal

from chb.figlib import FULL, figure
# end

H = 2.35


@figure("t6-09-zoom-into-a-bead", size=(FULL, H), kind="drawing",
        alt="Four round pictures in a row, each nearer than the one before. A bead, 4 millimetres wide. A piece of it with lumps and wide gaps, 10 micrometres. Tiny grains with narrow pores between them, 100 nanometres. One pore with crystals of metal on its walls and molecules in it, 10 nanometres.")
def way(c):
    page(c, FULL, H)
    r, y, xs = 1.42, 3.75, (1.6, 4.98, 8.36, 11.74)
    for i in range(3):
        for s in (1, -1):
            c.segment((xs[i] + 0.16, y + 0.12 * s), (xs[i + 1] - 0.55, y + 1.31 * s), color="mutedtext", width=0.8, dash="dashed", layer=FILL)
    bead(c, xs[0], y, r, spots=70)
    rect(c, xs[0] - 0.14, y - 0.14, xs[0] + 0.14, y + 0.14, colour="ink", width=1.2, layer=MARK)
    for x, q, turn in ((xs[1], 0.36, 0.3), (xs[2], 0.215, 1.1)):
        c.circle((x, y), r, fill="#ffffff", color=LINE, width=1.2)
        for i in range(-9, 10):
            for j in range(-9, 10):
                u, v = 2.12 * q * (i + j / 2), 2.12 * q * 0.866 * j
                a = 2.4 * (i * 7 + j * 3)
                px = x + u * math.cos(turn) - v * math.sin(turn) + 0.16 * q * math.cos(a)
                py = y + u * math.sin(turn) + v * math.cos(turn) + 0.16 * q * math.sin(a)
                if math.dist((px, py), (x, y)) < r - 0.85 * q:
                    c.circle((px, py), q * (0.86 + 0.1 * math.sin(a)), fill=tint(CLAY, 0.55), color=CLAY, width=1.0, layer=MARK)
        rect(c, x - 0.14, y - 0.14, x + 0.14, y + 0.14, colour="ink", width=1.2, layer=MARK)
    x = xs[3]
    c.circle((x, y), r, fill="#ffffff", color=LINE, width=1.2)
    for s in (1, -1):
        c.path([(x + 0.97 * r * math.cos(a), y + s * 0.97 * r * math.sin(a)) for a in [math.radians(28 + 124 * i / 30) for i in range(31)]] + [(x - 0.6, y + s * 0.62), (x, y + s * 0.5), (x + 0.6, y + s * 0.62)],
               closed=True, color=CLAY, width=1.0, fill=tint(CLAY, 0.55), layer=MARK)
    for px, s in ((x - 0.7, 1), (x + 0.35, 1), (x - 0.15, -1), (x + 0.8, -1)):
        crystal(c, px, y + s * 0.52, 0.17)
    for px, py in ((x - 1.05, y + 0.1), (x - 0.3, y - 0.12), (x + 0.25, y + 0.12)):
        mol(c, px, py, "A", 0.07)
    mol(c, x + 0.95, y - 0.02, "B", 0.07)
    for x, a, b in zip(xs, ("bead", "lumps", "tiny grains", "one pore"), ("4 mm", "10 µm", "100 nm", "10 nm wide")):
        words(c, x, 1.95, a)
        words(c, x, 1.45, b, colour="mutedtext")
    says(c, 13.35, 0.45, "drawn: the dark spots in the last picture are the metal", pos="left")
