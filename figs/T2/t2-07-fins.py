"""T2, Chapter 7, fig:hxr-fins. A tube with water and thin sheets of metal in the air."""

from _t2_07 import BACK, COLD, FULL, HEAT, STEEL, arrow, figure, flux, page, rect, words


@figure("t2-07-fins", size=(FULL, 3.0), kind="drawing",
        alt="Left: a bare tube cut along its length, with water inside and three arrows of heat into the air. Right: the same tube with twelve thin sheets above and below. "
            "The heat runs out along the sheets and leaves from both faces of each one.")
def views(c):
    page(c, FULL, 3.0)
    for x, w in ((0.7, 4.2), (6.5, 6.4)):
        rect(c, x, 3.1, x + w, 4.4, colour=None, fill=COLD, k=0.75, width=0, layer=BACK)
        for y in (3.0, 4.4):
            rect(c, x, y, x + w, y + 0.1, colour=STEEL, fill=STEEL, k=0.2, width=0.5)
        arrow(c, (x + 0.4, 3.75), (x + 1.6, 3.75), COLD)
        words(c, x + 1.8, 3.75, "warm water", pos="right")
    for a in (1.4, 2.8, 4.2):
        flux(c, (a, 4.6), (a, 5.5), "heat")
        flux(c, (a, 2.9), (a, 2.0), "heat")
    n = 12
    for i in range(n):
        a = 6.75 + 5.9 * i / (n - 1)
        rect(c, a - 0.045, 4.5, a + 0.045, 6.2, colour=STEEL, fill=STEEL, k=0.2, width=0.4)
        rect(c, a - 0.045, 1.3, a + 0.045, 3.0, colour=STEEL, fill=STEEL, k=0.2, width=0.4)
        if i in (2, 5, 8):
            for y in (4.9, 5.5, 2.5, 1.9):
                c.arrow((a + 0.07, y), (a + 0.42, y), color=HEAT, width=1.1)
                c.arrow((a - 0.07, y), (a - 0.42, y), color=HEAT, width=1.1)
    words(c, 2.8, 6.8, "a bare tube")
    words(c, 9.7, 6.8, "the same tube with fins")
    words(c, 2.8, 1.3, "little surface in the air", colour="mutedtext")
    words(c, 9.7, 0.6, "ten or more times the surface in the air", colour="mutedtext")
