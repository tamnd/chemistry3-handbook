import math

from _p8_03 import EDGE, HR, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
MARKS = [(0.15, "gaps that hold 100 m of water", "right"), (32, "pipes at the tips of a tree, 46 cm", "right"),
         (54, "pipes at the foot of its trunk, 28 cm", "left"), (500, "a glass tube, 30 mm", "above")]


@figure("p8-03-rise-against-radius", size=(0.95 * FULL, 2.85), kind="graph",
        alt="Height of water against the radius of the tube, both axes in steps of ten. A straight line falls from 149 metres at 0.1 "
            "micrometre to 15 millimetres at 1 millimetre. Marks lie at 0.15 micrometre and 100 metres, at 32 micrometres and 46 "
            "centimetres, at 54 micrometres and 28 centimetres, and at 0.5 millimetre and 30 millimetres.")
def rise(c):
    page(c, 0.95 * FULL, 2.85)
    f = ph.Frame(c, (-1, 3), (-2, 2.3), box=(1.6, 1.15, 10.6, 6.5))
    f.axes(r"\text{radius}", r"\text{height}", xticks=[-1, 0, 1, 2, 3], yticks=[-2, -1, 0, 1, 2],
           xticklabels=[r"0.1\ \text{\textmu m}", r"1\ \text{\textmu m}", r"10\ \text{\textmu m}", r"100\ \text{\textmu m}", r"1\ \text{mm}"],
           yticklabels=[r"1\ \text{cm}", r"10\ \text{cm}", r"1\ \text{m}", r"10\ \text{m}", r"100\ \text{m}"])
    f.curve(lambda x: math.log10(HR / 10 ** x), -1, 3, color=EDGE, width=2.2)
    for r, words, pos in MARKS:
        p = f(math.log10(r), math.log10(HR / r))
        dot(c, p, r=0.09)
        if pos == "left":
            c.text((p[0] - 0.2, p[1] - 0.15), STRUT + words, pos="left")
            continue
        c.text((p[0] + (0.2 if pos == "right" else 0.1), p[1] + (0.12 if pos == "right" else 0.35)), STRUT + words, pos="right")
