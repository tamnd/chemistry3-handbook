"""T6, Chapter 12, Section 12.5. Cells on a bubble that bursts."""

import math

from _t6 import GREY, TANK, WRONG, page, says, soft, tint, words
from _t6_12 import bubble, liquid

from chb.figlib import FILL, FULL, MARK, figure

H = 2.6


CELL = "#B7791F"


def cell(c, x, y, torn=False):
    if torn:
        for s in (-1, 1):
            c.path([(x + s * 0.05 + 0.16 * math.cos(t + (0 if s > 0 else math.pi)), y + 0.16 * math.sin(t + (0 if s > 0 else math.pi))) for t in [-1.3 + 2.6 * j / 12 for j in range(13)]], color=CELL, width=1.4, layer=MARK)
        return
    c.circle((x, y), 0.16, fill=tint(CELL, 0.65), color=CELL, width=1.1, layer=MARK)
    c.circle((x + 0.03, y), 0.06, fill=CELL, color=CELL, width=0.4, layer=MARK)


@figure("t6-12-tender-cells", size=(FULL, H), kind="drawing",
        alt="Three steps. A bubble with cells on its skin rises in the liquid. It lies under the surface with a thin skin of liquid above it. The skin tears, a drop jumps up, and the cells are pulled along; two of them are torn.")
def way(c):
    page(c, FULL, H)
    top = 4.5
    for i, name in enumerate(("The cells ride up.", "The skin gets thin.", "The skin tears.")):
        x0 = 0.15 + 4.5 * i
        words(c, x0 + 2.1, 6.15, name)
        liquid(c, x0, 0.9, x0 + 4.2, top, share=0.85)
        if i < 2:
            y = 2.5 if i == 0 else 3.72
            x = x0 + 2.1
            if i == 0:
                c.segment((x0, top), (x0 + 4.2, top), color=TANK, width=1.6)
                c.arrow((x + 1.75, 2.0), (x + 1.75, 3.1), color=GREY, width=1.5)
            else:
                c.path([(x0, top), *[(x + 1.3 * math.cos(t), 3.72 + 1.0 * math.sin(t)) for t in [math.pi * (0.72 - 0.44 * j / 20) for j in range(21)]], (x0 + 4.2, top)], color=TANK, width=1.6, fill=tint(TANK, 0.85), closed=False)
            bubble(c, x, y, 0.9, width=1.4)
            for k, a in enumerate((-160, -125, -90, -55, -20, 20, 160)):
                cell(c, x + 1.07 * math.cos(math.radians(a)), y + 1.07 * math.sin(math.radians(a)))
        else:
            x = x0 + 2.1
            hole = [(x - 1.0, top), (x - 0.8, 3.9), (x - 0.4, 3.45), (x, 3.75), (x + 0.4, 3.45), (x + 0.8, 3.9), (x + 1.0, top)]
            c.path([(x - 1.0, top + 0.03), *soft(hole)[1:-1], (x + 1.0, top + 0.03)], closed=True, color=None, width=0, fill="#ffffff", layer=FILL)
            c.path([(x0, top), *soft(hole), (x0 + 4.2, top)], color=TANK, width=1.6)
            c.path(soft([(x - 0.18, 3.62), (x - 0.12, 4.4), (x - 0.14, 5.1), (x, 5.35), (x + 0.14, 5.1), (x + 0.12, 4.4), (x + 0.18, 3.62)]), color=TANK, width=1.2, fill=tint(TANK, 0.75))
            for s in (-1, 1):
                c.path([(x + s * 0.5, 4.75), (x + s * 1.15, 4.95)], color=WRONG, width=1.4, arrow="->")
            for dx, dy in ((-1.05, 3.4), (-0.55, 3.0), (0.55, 3.0), (1.05, 3.4)):
                cell(c, x + dx, dy)
            cell(c, x - 0.75, 5.3, torn=True)
            cell(c, x + 0.72, 5.4, torn=True)
    cell(c, 0.4, 0.4)
    words(c, 0.7, 0.4, "a cell", pos="right")
    cell(c, 2.2, 0.4, torn=True)
    words(c, 2.5, 0.4, "a torn cell", pos="right")
    says(c, 13.35, 0.35, "drawn, not to scale")
