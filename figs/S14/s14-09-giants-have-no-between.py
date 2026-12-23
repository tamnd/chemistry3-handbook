"""S14, Chapter 9, fig:gec-no-between. Substances with molecules, and substances without."""

import math

from _s14 import MINUS, PLUS, page
from _s14_09 import HOLD, hold

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"


@figure("s14-09-giants-have-no-between", size=(FULL, 2.3), kind="drawing",
        alt="Two frames. Left: made of molecules, with pictures of water, methane and iodine, whose molecules are joined only by dots; the weak hold lets go. Right: no "
            "molecules, with pictures of salt, copper and diamond, in which every particle is held to all its neighbours; the strong hold itself must give way.")
def kinds(c):
    page(c, FULL, 2.3)
    for x, head, foot, names, colour in ((0.15, "made of molecules", "melts and boils when the dots let go", ("water", "methane", "iodine"), HOLD),
                                         (6.9, "no molecules", "melts only when the strong hold gives way", ("salt", "copper", "diamond"), "#B45309")):
        c.rounded_rect(x, 0.2, x + 6.4, 5.6, 0.14, color=colour, width=1.2, fill=tint(colour, 0.96))
        c.text((x + 3.2, 5.15), head, color=colour)
        c.text((x + 3.2, 0.6), foot, size="small")
        for k, n in enumerate(names):
            c.text((x + 1.1 + 2.1 * k, 1.45), r"\strut " + n, size="small")
    for (x, y), turn in (((0.75, 3.75), 20), ((1.65, 4.0), 150), ((0.85, 2.55), 250), ((1.75, 2.75), 60)):
        ch.molecule(c, (x, y), "H2O", r=0.24, turn=turn, show="none")
    for p, q in (((1.05, 3.85), (1.35, 3.95)), ((0.78, 3.42), (0.83, 2.88)), ((1.7, 3.66), (1.74, 3.1)), ((1.15, 2.62), (1.42, 2.7))):
        hold(c, p, q, step=0.12)
    for x, y in ((2.85, 3.8), (3.85, 4.05), (2.95, 2.6), (3.9, 2.8)):
        ch.molecule(c, (x, y), "CH4", r=0.2, turn=20 * y, show="none")
    for p, q in (((3.22, 3.88), (3.45, 3.95)), ((2.88, 3.42), (2.92, 2.98)), ((3.87, 3.66), (3.89, 3.2)), ((3.33, 2.67), (3.52, 2.71))):
        hold(c, p, q, step=0.12)
    for k, (x, y) in enumerate(((5.0, 4.0), (5.75, 3.6), (4.9, 2.95), (5.65, 2.5))):
        ch.molecule(c, (x, y), "I2", r=0.23, turn=60, show="none")
    for p, q in (((5.25, 3.85), (5.5, 3.72)), ((4.95, 3.55), (4.93, 3.4)), ((5.15, 2.8), (5.4, 2.65)), ((5.72, 3.15), (5.68, 2.95))):
        hold(c, p, q, step=0.1)
    for i in range(4):
        for j in range(4):
            q = (7.35 + 0.44 * i, 2.45 + 0.44 * j)
            plus = (i + j) % 2
            c.circle(q, 0.15 if plus else 0.26, fill=tint(PLUS if plus else MINUS, 0.5), color="ink", width=0.6)
    c.polygon([(9.2, 2.15), (10.95, 2.15), (10.95, 4.1), (9.2, 4.1)], fill=tint(MINUS, 0.82), color="muted", width=0.6)
    for i in range(3):
        for j in range(4):
            c.circle((9.42 + 0.52 * i + (0.24 if j % 2 else 0), 2.42 + 0.47 * j), 0.2, fill="#D98F5C", color="ink", width=0.6)
    r = 0.375
    ring = [(r * math.sin(math.radians(60 * k)), r * math.cos(math.radians(60 * k))) for k in range(6)]
    lines = set()
    for j, row in enumerate(((11.875, 12.525), (11.55, 12.2, 12.85), (11.875, 12.525))):
        for x in row:
            at = [(round(x + u, 2), round(2.55 + 1.5 * r * j + v, 2)) for u, v in ring]
            lines |= {tuple(sorted((at[k - 1], at[k]))) for k in range(6)}
    for a, b in sorted(lines):
        c.segment(a, b, width=1.6)
    for q in sorted({q for w in lines for q in w}):
        c.circle(q, 0.09, fill="#43474D", color="ink", width=0.5)
