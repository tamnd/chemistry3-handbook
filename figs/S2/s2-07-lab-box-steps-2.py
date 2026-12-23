"""S2, Chapter 7, fig:rai-lab-box-steps-2. Lab, steps 4 to 6: wait ten minutes, look from the side, the grown-up lifts one edge of the lid."""

from _s2 import (
    INK,
    PEOPLE,
    TABLE,
    Art,
    box,
    clock,
    ground,
    number,
    page,
    person,
    strip,
    towel,
    tube,
)
from _s2_07 import FEW, LID, SMALL, down, hang, rainbox
from _s2_steam import tag
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-lab-box-steps-2", size=(FULL, 2.7), kind="drawing",
        alt="Three pictures. One: a clock with ten minutes coloured, and the two boxes with lids on the table. Two: Mai looks from the side at the box "
            "with warm water, and many drops hang under its lid. The box with cold water has a few small drops. Three: the hand of the grown-up lifts "
            "one edge of a lid. The drops run down along it, and a large one falls into the box.")
def lab_box_steps_2(c):
    page(c, FULL, 2.7)
    bs = strip(c, 3, FULL, 2.7)
    for k, (x0, y0, x1, y1) in enumerate(bs):
        m = (x0 + x1) / 2
        if k == 1:
            person(c, "mai", (m, y0 + 0.55), 0.74, left=None, right=None, look=(0.8, -1), mood="o")
        ground(c, x0, y0, x1, y1, floor=y0 + 2.3, wall=None, under=TABLE)
        if k == 2:
            towel(Art(c, (m, y0 + 1.0), 1.0), 1.9)
            a = Art(c, (m, y0 + 1.0), 0.95)
            rainbox(a, None, level=0.55, falling=[(-1.2, 1.25, 0.2)])
            t = Art(c, a.T((-1.95, 2.0))[0], 0.95, turn=20)
            fill, line = LID["cool"]
            t.shape(box(0.0, 0.0, 3.9, 0.2, 0.06), fill, line, 1.6)
            for x, r in ((0.62, 0.24), (1.25, 0.16), (1.9, 0.1), (2.5, 0.08), (3.2, 0.07)):
                hang(t, x, 0.0, r)
            down(c, t.T((2.6, 0.55))[0], t.T((1.3, 0.55))[0], "#5B6472", 3.6)
            e = t.T((3.75, 0.1))[0]
            for w0, w1, p, soft in ((0.42, 0.36, e, True), (0.62, 0.55, (e[0] - 0.02, e[1] + 0.85), False)):
                Art(c).shape(tube([(e[0] - 0.05, y1 - 0.12), (e[0] - 0.05, y1 - 0.5), p], w0, w1, soft=soft), PEOPLE["grandfather"]["skin" if soft else "top"])
            Art(c).dot(e, 0.24, PEOPLE["grandfather"]["skin"], INK, 1.1)
        else:
            towel(Art(c, (m, y0 + 0.95), 1.0), 2.05)
            for s, word in ((-1, "cold"), (1, "warm")):
                rainbox(Art(c, (m + 1.03 * s, y0 + 0.95), 0.5), "cool", () if k == 0 else FEW if s < 0 else [(x, 1.25 * r) for x, r in SMALL])
                tag(Art(c, (m + 1.03 * s, y0 + 0.44), 1.0), (0, 0), word)
            if k == 0:
                clock(Art(c, (m, y0 + 4.2), 1.2), 10, 10, 10)
        c.path(box(x0, y0, x1, y1, 0.3), closed=True, color="#C9B99C", width=1.0)
        number(c, (x0 + 0.5, y1 - 0.5), k + 1)
