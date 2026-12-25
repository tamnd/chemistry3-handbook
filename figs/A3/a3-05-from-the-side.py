"""A3, Chapter 5, fig:glw-from-the-side. An instrument for a glow, seen from above."""

from _a3_05 import BACK, FILL, FULL, GLASS, GLOW, IN, RIGHT, cos, lamp, page, photon, pi, rect, sin, tint, words

from chb.figlib import figure


@figure("a3-05-from-the-side", size=(FULL, 3.2), kind="drawing",
        alt="A square cell seen from above. On the left a lamp and a selector for 350 nanometres; a violet beam goes through "
            "the cell into a black trap on the right. The cell glows blue in all directions. On the side, at a right angle to "
            "the beam, stand a second selector for 450 nanometres and the detector.")
def fig(c):
    page(c, FULL, 3.2)
    y, x = 2.15, 7.3
    lamp(c, 1.1, y)
    words(c, 1.1, y - 1.2, "lamp")
    c.path([(1.6, y - 0.16), (11.2, y - 0.16), (11.2, y + 0.16), (1.6, y + 0.16)], closed=True, color=None, fill=tint(IN, 0.7), layer=BACK)
    c.arrow((2.0, y), (3.0, y), color=IN, width=1.2)
    c.arrow((9.2, y), (10.4, y), color=IN, width=1.2)
    for u, v, w, h, rows in ((3.3, y, 1.7, 1.1, ("selector 1", "350 nm")), (x, 5.0, 2.6, 0.95, ("selector 2", "450 nm")), (x, 6.85, 2.6, 0.9, ("detector",))):
        ink = RIGHT if rows[0] == "detector" else "#86198F"
        u0 = u - w / 2 + (0.75 if u < 4 else 0)
        rect(c, u0, v - h / 2, u0 + w + (0.3 if u < 4 else 0), v + h / 2, color=ink, fill=ink, k=0.86, width=1.3)
        words(c, u0 + (w + (0.3 if u < 4 else 0)) / 2, v + (0.21 if len(rows) > 1 else 0), *rows, color=ink)
    rect(c, x - 0.95, y - 0.95, x + 0.95, y + 0.95, color=GLASS, fill="#CFE8F7", k=0.75, width=1.8, layer=FILL)
    c.path([(x - 0.95, y - 0.16), (x + 0.95, y - 0.16), (x + 0.95, y + 0.16), (x - 0.95, y + 0.16)], closed=True, color=None, fill=tint(GLOW, 0.3), layer=FILL)
    for a in (90, 60, 120, 215, 270, 325):
        r0, r1 = 0.25, 1.9 if a == 90 else 1.55
        t = a * pi / 180
        photon(c, (x + r0 * cos(t), y + r0 * sin(t)), (x + r1 * cos(t), y + r1 * sin(t)), color=GLOW, wave=0.3, high=0.06, width=1.0)
    c.arrow((x, 5.55), (x, 6.3), color=GLOW, width=1.6)
    rect(c, 11.0, y - 0.6, 11.7, y + 0.6, color="ink", fill="#111827", k=0.25)
    words(c, 11.35, y - 1.0, "trap")
    words(c, x - 1.15, y + 1.3, "cell", pos="left")
    words(c, x + 1.35, 3.85, "a right angle", pos="right", color="mutedtext")
    words(c, 0.4, 7.55, "seen from above", pos="right", color="mutedtext")
