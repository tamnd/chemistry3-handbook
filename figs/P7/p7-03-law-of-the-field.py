"""P7, Chapter 3, fig:com-law-of-the-field. A thin shell round the ion: fewer field lines go out than came in."""

import math

from _p7 import ANION, CATION, STRUT, ion, page, tint

from chb.figlib import BACK, FULL, figure

LINES, STOP = 16, (1, 5, 8, 12)


@figure("p7-03-law-of-the-field", size=(FULL, 2.9), kind="drawing",
        alt="A plus ion in the middle of a thin shell. Sixteen field lines go from the ion to the shell. Four of them end on minus signs inside the "
            "shell, and twelve go on outside. At the right: 16 lines in, 4 end on the charge of the shell, 12 lines out.")
def shell(c):
    page(c, FULL, 2.9)
    x, y, r0, r1, out = 4.0, 3.68, 1.75, 2.3, 3.35
    c.circle((x, y), r1, width=0.9, color="muted", fill=tint(ANION, 0.86), layer=BACK)
    c.circle((x, y), r0, width=0.9, color="muted", fill="white", layer=BACK)
    for k in range(LINES):
        a = math.radians(360 * (k + 0.5) / LINES)
        u = (math.cos(a), math.sin(a))
        end = 2.0 if k in STOP else out
        p, q = (x + 0.3 * u[0], y + 0.3 * u[1]), (x + end * u[0], y + end * u[1])
        c.arrow(p, (x + 1.25 * u[0], y + 1.25 * u[1]), color=CATION, width=0.8)
        if k in STOP:
            c.segment(p, q, color=CATION, width=0.8)
            ion(c, *q, -1, 0.14)
        else:
            c.arrow(p, q, color=CATION, width=0.8)
    ion(c, x, y, 1, 0.3)
    assert len(STOP) == 4
    c.text((8.1, 5.6), STRUT + "16 lines go in through the inner skin", pos="right", gap=0)
    c.text((8.1, 4.75), STRUT + "4 end on the minus of the shell", pos="right", gap=0)
    c.text((8.1, 3.9), STRUT + "12 go out through the outer skin", pos="right", gap=0)
    c.label((8.1, 2.6), r"-4\pi r^2\varphi'\ \text{gets smaller by the}", pos="right", gap=0)
    c.text((8.1, 2.1), STRUT + "charge between the skins", pos="right", gap=0)
