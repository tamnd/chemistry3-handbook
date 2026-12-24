"""P7, Chapter 1, fig:mob-wrong-swimming-electron. A wrong drawing and a right one of the way of the charge."""

from _p7 import ANION, CATION, ELECTRON, STRUT, electron, ion, page
from _p7_01 import cell

from chb.figlib import FULL, MARK, figure

COLOURS = "real"


@figure("p7-01-wrong-swimming-electron", size=(FULL, 2.6), kind="drawing",
        alt="Two drawings of a box with a zinc strip and a copper strip joined by a wire. Left, crossed out: an electron goes "
            "through the wire to the copper and on through the liquid back to the zinc. Right: the electrons go through the wire "
            "and end at the copper. In the liquid a plus ion goes to the copper and a minus ion goes to the zinc.")
def swimming(c):
    page(c, FULL, 2.6)
    for x0, wrong in ((0.5, True), (7.4, False)):
        x1 = x0 + 5.4
        p, q = cell(c, x0, 1.1, x1, 3.6, 3.25)
        c.path([p, (p[0], 5.3), (q[0], 5.3), q], width=1.0)
        for x in (p[0] + 0.9, p[0] + 2.7):
            electron(c, x, 5.3, 0.17)
            c.arrow((x + 0.24, 5.3), (x + 0.95, 5.3), color=ELECTRON, width=1.2)
        if wrong:
            y = 2.2
            c.path([(q[0], 3.0), (q[0], y), (p[0], y), (p[0], 3.0)], color=ELECTRON, width=1.4, dash="dashed", arrow="->", layer=MARK)
            electron(c, (p[0] + q[0]) / 2, y, 0.17)
            for s in (-1, 1):
                c.segment((x0 + 1.75, 2.2 - 0.8 * s), (x1 - 1.75, 2.2 + 0.8 * s), color="#A3322A", width=2.2, layer=MARK)
        else:
            c.arrow((q[0], 4.0), (q[0], 2.75), color=ELECTRON, width=1.4, layer=MARK)
            c.segment((q[0] - 0.14, 2.6), (q[0] + 0.14, 2.6), color=ELECTRON, width=2.0, layer=MARK)
            ion(c, x0 + 1.5, 2.65, 1, 0.2)
            c.arrow((x0 + 1.76, 2.65), (x0 + 3.0, 2.65), color=CATION, width=1.2)
            ion(c, x1 - 1.5, 1.75, -1, 0.2)
            c.arrow((x1 - 1.76, 1.75), (x1 - 3.0, 1.75), color=ANION, width=1.2)
        c.text(((x0 + x1) / 2, 0.6), STRUT + ("wrong" if wrong else "right"))
    c.text((0.75 + 0.35, 4.35), STRUT + "zinc", pos="right", gap=0)
    c.text((5.3, 4.35), STRUT + "copper", pos="left", gap=0)
