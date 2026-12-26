"""F7, Chapter 3, fig:fbd-lab-sheet. The sheet of the lab: how to cut it, and the two ways to fold it."""

import math

from _f7_03 import DARK, FOOT, PAPER, SHADE, page, sheet

from chb.figlib import FULL, figure


@figure("f7-03-lab-paper-s4-sheet", size=(FULL, 3.0), kind="drawing",
        alt="Left the shape to cut out: a square of 8 cm with one flap of 2.5 cm by 2.5 cm on each side. The flap of the lower side sits at the right corner, and the others follow in the same way when you turn the sheet. Broken lines between the square and the flaps are the folds. Right the two folded sheets: A with the flaps up, down, up, down, and B with all four flaps up.")
def cut(c):
    page(c, FULL, 3.0)
    lo, hi = FOOT["right"][1], FOOT["right"][0]
    s = 1.65                                                                   # 4 cm of the sheet
    x, y = 3.15, 4.0
    flap = 2.5 / 4
    assert abs((hi - lo) - flap) < 0.01
    put = lambda p, k: (x + s * (p[0] * math.cos(math.radians(90 * k)) - p[1] * math.sin(math.radians(90 * k))),
                        y + s * (p[0] * math.sin(math.radians(90 * k)) + p[1] * math.cos(math.radians(90 * k))))
    c.path([put(p, 0) for p in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=None, fill=PAPER)
    for k in range(4):
        c.path([put(p, k) for p in ((1, 1 - flap), (1, 1), (1 + flap, 1), (1 + flap, 1 - flap))], closed=True, color=None, fill=SHADE)
        c.path([put(p, k) for p in ((1, -1), (1, 1 - flap), (1 + flap, 1 - flap), (1 + flap, 1), (1, 1))], color=DARK, width=1.4)
        c.segment(put((1, 1 - flap), k), put((1, 1), k), color=DARK, width=0.9, dash="dashed")
    left, low = x - s, y - s * (1 + flap) - 0.3
    c.segment((left, y - s - 0.0), (left, low - 0.12), color="muted", width=0.7)
    c.segment((x + s, y - s), (x + s, low - 0.12), color="muted", width=0.7)
    c.arrow((x - 0.05, low), (left, low), color="muted", width=0.9)
    c.arrow((x - 0.05, low), (x + s, low), color="muted", width=0.9)
    c.text((x, low - 0.32), "8 cm", size="small")
    c.text((x + s * (1 - flap / 2), y - s * (1 + flap / 2)), "2.5", size="small")
    c.text((x + s * (1 + flap / 2), y + s * (1 - flap / 2)), "2.5", size="small")
    c.segment((6.75, 0.5), (6.75, 7.1), color="light", width=0.8)
    for name, signs, words, yy in (("A", (1, -1, 1, -1), ("in turn", "up and down"), 5.55), ("B", (1, 1, 1, 1), ("all four", "up"), 2.0)):
        c.text((7.3, yy + 1.0), name, color=DARK)
        sheet(c, (24, 26, 1.05, (9.3, yy)), signs)
        c.text((12.1, yy + 0.25), words[0], size="small")
        c.text((12.1, yy - 0.25), words[1], size="small")
