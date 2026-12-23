"""S2, Chapter 7, fig:rai-lab-box-steps-1. Lab, steps 1 to 3: the grown-up pours the water, Mai comes to the table, the lids go on."""

from _s2 import (
    INK,
    PEOPLE,
    TABLE,
    WATER,
    WATER_EDGE,
    Art,
    box,
    ground,
    number,
    page,
    person,
    strip,
    towel,
    tube,
)
from _s2_07 import LID, down, lean, rainbox
from _s2_steam import tag
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-lab-box-steps-1", size=(FULL, 2.7), kind="drawing",
        alt="Three pictures. One: the grown-up pours water from a clear jug into one of two equal boxes on a towel. Mai is not there. Two: Mai sits at "
            "the table behind the two boxes, which are marked cold and warm. Three: the hands of the grown-up lay a cool lid on one box, and the other "
            "box has its lid already.")
def lab_box_steps_1(c):
    page(c, FULL, 2.7)
    bs = strip(c, 3, FULL, 2.7)
    for k, (x0, y0, x1, y1) in enumerate(bs):
        m = (x0 + x1) / 2
        if k == 0:
            person(c, "grandfather", (m - 0.5, y0 + 0.75), 0.6, left=None, right=(2.05, 3.0), look=(1, -1))
        elif k == 1:
            person(c, "mai", (m, y0 + 0.85), 0.66, left=None, right=None, look=(-0.6, -1))
        ground(c, x0, y0, x1, y1, floor=y0 + 2.3, wall=None, under=TABLE)
        towel(Art(c, (m, y0 + 0.95), 1.0), 2.05)
        for s, word in ((-1, "cold"), (1, "warm")):
            a = Art(c, (m + 1.03 * s, y0 + 0.95), 0.5)
            rainbox(a, "cool" if k == 2 and s < 0 else None, level=None if k == 0 and s > 0 else 0.55)
            if k:
                tag(Art(c, (m + 1.03 * s, y0 + 0.44), 1.0), (0, 0), word)
        if k == 0:
            q = Art(c, (m + 1.75, y0 + 3.2), 0.5, turn=62)
            lean(q, 0.42)
            lip = q.T((-1.0, 2.3))[0]
            for color, w in ((WATER_EDGE, 5.0), (WATER, 3.2)):
                Art(c).stroke([(lip[0] - 0.04, lip[1] - 0.05), (lip[0] - 0.07, y0 + 1.0)], color, w, soft=False)
        if k == 2:
            fill, line = LID["cool"]
            b = Art(c, (m + 1.03, y0 + 3.1), 0.5)
            b.shape(box(-1.95, 0, 1.95, 0.2, 0.06), fill, line, 1.6)
            for s in (-1, 1):
                x = m + 1.03 + 0.66 * s
                for w0, w1, top, y in ((0.42, 0.36, False, 3.25), (0.6, 0.52, True, 4.2)):
                    Art(c).shape(tube([(x + 0.1 * s, y0 + 5.6), (x + 0.1 * s, y0 + 4.9), (x, y0 + y)], w0, w1, soft=not top), PEOPLE["grandfather"]["top" if top else "skin"])
                Art(c).dot((x, y0 + 3.2), 0.22, PEOPLE["grandfather"]["skin"], INK, 1.1)
            down(c, (m + 1.03, y0 + 2.95), (m + 1.03, y0 + 2.2), "#5B6472")
        c.path(box(x0, y0, x1, y1, 0.3), closed=True, color="#C9B99C", width=1.0)
        number(c, (x0 + 0.5, y1 - 0.5), k + 1)
