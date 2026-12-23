"""S2, Chapter 4, fig:boa-lab-line-steps-1. Steps 1 to 3 of the lab."""

from _s2 import INK, PEOPLE, WATER_EDGE, Art, box, jug, number, page, person, strip, tube
from _s2_04 import cup, reach

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-lab-line-steps-1", size=(FULL, 3.0), kind="drawing",
        alt="Three pictures. One: Mai pours water from a small jug into a clear cup on the table. Two: the grandfather puts a strip of paper "
            "tape on the cup, with its upper edge at the top of the water. Three: the grandfather sets the open cup into the freezer, where "
            "it stands flat.")
def lab_line_steps_1(c):
    page(c, FULL, 3.0)
    hold = []

    def behind(k, b):
        if k < 2:
            hold.append(person(c, ("mai", "grandfather")[k], (b[0] + (2.9 if k == 0 else 2.75), b[1] + (1.0 if k == 0 else 0.6)), 0.62, left=None, right=(1.0, 2.0) if k == 0 else None, look=(-0.7, -1.0), legs=False))

    boxes = strip(c, 3, FULL, 3.0, top=2.2, behind=behind)
    x, y = boxes[0][:2]
    cup(Art(c, (x + 1.15, y + 0.5), 0.95), 0.7, False, None)
    Art(c).stroke([(x + 1.17, y + 2.6), (x + 1.15, y + 1.18)], WATER_EDGE, 4.0)
    jug(Art(c, (x + 2.55, y + 2.44), 0.55, turn=60, flip=True))
    reach(hold[0], "mai", -1, (x + 2.28, y + 3.35))
    x, y = boxes[1][:2]
    cup(Art(c, (x + 2.1, y + 0.45), 1.3), 1.2, False, 1.2, tape=True)
    reach(hold[1], "grandfather", -1, (x + 1.35, y + 1.55), (x + 1.85, y + 1.85))
    reach(hold[1], "grandfather", 1, (x + 3.15, y + 1.45), (x + 2.75, y + 1.6))
    b = boxes[2]
    a, (x, y) = Art(c), b[:2]
    a.shape(box(*b, 0.3), "#FFF6E3", None)
    a.shape(box(x + 0.95, y + 0.35, x + 4.0, b[3] - 1.0, 0.12), "#EEF2F6", "#46505C", 1.8)
    a.shape(box(x + 1.2, y + 0.65, x + 3.75, b[3] - 1.3, 0.08), "#CFE6F2", "#46505C", 1.3)
    a.stroke([(x + 1.2, y + 3.0), (x + 3.75, y + 3.0)], "#46505C", 2.2, soft=False)
    cup(Art(c, (x + 2.6, y + 0.68), 1.0), 1.2, False, 1.2, tape=True)
    a.shape([(x + 0.95, y + 0.35), (x + 0.95, b[3] - 1.0), (x + 0.3, b[3] - 1.45), (x + 0.3, y + 0.05)], "#DDE4EB", "#46505C", 1.8)
    a.shape(tube([(x + 3.55, y + 1.85), (x + 3.2, y + 1.45)], 0.34, 0.32), PEOPLE["grandfather"]["skin"], INK, 1.2)
    a.shape([(min(u, b[2]), v) for u, v in tube([(x + 4.7, y + 3.1), (x + 3.5, y + 1.8)], 0.6, 0.45)], PEOPLE["grandfather"]["top"], INK, 1.2)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    number(c, (b[0] + 0.5, b[3] - 0.5), 3)
