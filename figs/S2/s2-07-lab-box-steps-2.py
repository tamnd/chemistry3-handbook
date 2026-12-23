"""S2, Chapter 7, fig:rai-lab-box-steps-2. Lab, steps 4 to 7: wait ten minutes, look from the side, the grown-up pushes the tiny drops together with a card."""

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
            "with warm water, and many drops hang under its lid. The box with cold water has two small drops. Three: the grown-up holds a lid flat over "
            "its box and pushes the tiny drops under it together with the edge of a plastic card. A large drop falls into the box.")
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
            rainbox(a, None, level=0.55, falling=[(0.05, 1.5, 0.22)])
            t = Art(c, a.T((-1.95, 3.0))[0], 0.95)
            fill, line = LID["cool"]
            t.shape(box(0.0, 0.0, 3.9, 0.2, 0.06), fill, line, 1.6)
            for x, _ in SMALL[:5]:
                hang(t, x + 1.95, 0.0, 0.07)
            hang(t, 2.02, 0.0, 0.24)
            t.shape([(2.32, 0.0), (2.46, 0.0), (3.1, -0.75), (2.96, -0.75)], "#F4C542", "#8A6A1E", 1.2)
            down(c, t.T((3.5, -0.38))[0], t.T((2.92, -0.38))[0], "#5B6472", 3.2)
            skin, top = PEOPLE["grandfather"]["skin"], PEOPLE["grandfather"]["top"]
            for p, up in ((t.T((0.12, 0.1))[0], 1), (t.T((3.03, -0.8))[0], -1)):
                q = [(x0 + 0.3, p[1] + 0.85), (x0 + 0.32, p[1] + 0.35), p] if up > 0 else [(x1 - 0.32, p[1] - 0.72), (x1 - 0.42, p[1] - 0.35), p]
                Art(c).shape(tube(q, 0.4, 0.32, soft=True), skin)
                Art(c).shape(tube([q[0], q[1]], 0.5, 0.46, soft=False), top)
                Art(c).dot(p, 0.2, skin, INK, 1.1)
        else:
            towel(Art(c, (m, y0 + 0.95), 1.0), 2.05)
            for s, word in ((-1, "cold"), (1, "warm")):
                rainbox(Art(c, (m + 1.03 * s, y0 + 0.95), 0.5), "cool", () if k == 0 else FEW[:2] if s < 0 else [(x, 1.25 * r) for x, r in SMALL])
                tag(Art(c, (m + 1.03 * s, y0 + 0.44), 1.0), (0, 0), word)
            if k == 0:
                clock(Art(c, (m, y0 + 4.2), 1.2), 10, 10, 10)
        c.path(box(x0, y0, x1, y1, 0.3), closed=True, color="#C9B99C", width=1.0)
        number(c, (x0 + 0.5, y1 - 0.5), k + 1)
