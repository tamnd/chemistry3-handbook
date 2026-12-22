"""P2, Chapter 6, fig:fas-clock-one-by-one. The clock in three views at 60 s: the glass, a box with 20 molecules, curves.

The still picture of interactive/clock-one-by-one, with the numbers of sims/P2/one-by-one.
"""

import os

from _p2_06 import IODIDE, IODINE, ROOT, VITC, cells, iodide, vitamin

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as pl

OUT = os.path.join(ROOT, "sims", "P2", "one-by-one", "out")
CURVE = pl.read_table(os.path.join(OUT, "curve.csv"))
BOX = pl.read_table(os.path.join(OUT, "boxes.csv"))
NOW, ATOMS, START = 60, 42, 20
EACH = CURVE["vitamin_c_mM"][0] / START                # mmol/L, one molecule of vitamin C in the box
_row = list(BOX["t_s"]).index(NOW)
LEFT, FREE = int(BOX["vitamin_c_1"][_row]), int(BOX["iodine_1"][_row])
assert (LEFT, FREE) == (7, 0)


@figure("p2-06-clock-one-by-one", size=(FULL, 2.75), kind="three-views",
        alt="Three views of the clock at 60 seconds. The glass is clear. A box holds 42 iodide ions and 20 molecules of "
            "vitamin C, of which 7 are left. A graph shows vitamin C in steps for the box and as a straight line for "
            "the glass; the box is lower than the line at 60 seconds. Iodine stays at zero until about 120 seconds.")
def clock_one_by_one(c):
    for x, words in ((2.0, "what you see"), (9.2, "what the particles do"), (20.4, "what the symbols say")):
        c.text((x, 11.3), words)
    c.path([(0, 6.4), (0, 1.8), (4, 1.8), (4, 6.4)], color=None, fill=tint("muted", 0.92), closed=True, layer=BACK)
    c.segment((0, 6.4), (4, 6.4), color="muted", width=0.5)
    c.path([(-0.15, 8.0), (0, 7.8), (0, 1.8), (4, 1.8), (4, 7.8), (4.15, 8.0)], width=1.0)
    c.text((2, 1.0), "60 s: clear")
    c.rounded_rect(5.3, 0.6, 13.1, 10.6, 0.3, color="muted", width=0.6)
    at = cells(5.4, 0.7, 13.0, 10.5, 7, 9, 3)
    signs = [vitamin] * LEFT + [lambda c, p, **kw: vitamin(c, p, used=True, **kw)] * (START - LEFT)
    signs += [iodide] * ATOMS
    for p, sign in zip(at, signs, strict=False):
        sign(c, p, r=0.3 if sign is not iodide else 0.17)
    f = pl.Frame(c, (0, 300), (0, 7), box=(15.4, 0.9, 25.0, 9.4))
    f.axes("t", "c", "s", "mmol/L", xticks=(0, 100, 200, 300), yticks=(0, 2, 4, 6), over=0.5)
    c.curve(f.pts(CURVE["t_s"], CURVE["iodide_mM"]), color=IODIDE, width=1.4)
    c.curve(f.pts(CURVE["t_s"], CURVE["iodine_mM"]), color=IODINE, width=1.6)
    c.curve(f.pts(CURVE["t_s"], CURVE["vitamin_c_mM"]), color=VITC, width=1.6)
    stairs = []
    for t, n in zip(BOX["t_s"], BOX["vitamin_c_1"], strict=True):
        if stairs and n != stairs[-1][1]:
            stairs.append((t, stairs[-1][1]))
        if t <= 125:
            stairs.append((t, n))
    c.path([f(t, n * EACH) for t, n in stairs], color=VITC, width=0.7)
    c.path([f(NOW, 0), f(NOW, 7)], color="muted", width=0.6, dash="dashed")
    c.point(f(NOW, LEFT * EACH), color=VITC, r=2.2)
    c.text(f(215, 5.6), "iodide", color=IODIDE, pos="above right", gap=2)
    c.text(f(100, 2.2), "vitamin C", color=VITC, pos="right", gap=0)
    c.text(f(235, 0.85), "iodine", color=IODINE, pos="center")
    c.text((7.0, -0.7), "not to scale", color="muted")
    for x, sign, words in ((0.5, iodide, "iodide"), (11.0, vitamin, "vitamin C"),
                           (17.0, lambda c, p, **kw: vitamin(c, p, used=True, **kw), "vitamin C, used")):
        sign(c, (x, -0.7), r=0.3 if sign is not iodide else 0.17)
        c.text((x + 0.4, -0.7), words, pos="right")
