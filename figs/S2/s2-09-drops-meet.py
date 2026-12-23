"""S2, Chapter 9, fig:drp-drops-meet. Two drops on baking paper roll near each other, touch, and are one."""

from _s2 import INK, PEOPLE, WATER_EDGE, Art, page, strip
from _s2_09 import HIGH, WIDE, drops_hill, hill, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-drops-meet", size=(FULL, 1.75), kind="story",
        alt="Three pictures. One: the hand of Sam lifts the left side of a sheet of baking paper a little, and two drops of water lie on the sheet, a large one and a small one. Two: the drops "
            "touch. Three: there is one drop, larger than each of the two.")
def drops_meet(c):
    page(c, FULL, 1.75)
    boxes = strip(c, 3, FULL, 1.75)
    for k, b in enumerate(boxes):
        x, mm = (b[0] + b[2]) / 2 + 0.15, 0.165
        a = Art(c, (x, 0.95), 1.0, turn=(-7, -4, 0)[k])
        sheet(a, 3.55, 1.5)
        if k == 0:
            skin = PEOPLE["sam"]["skin"]
            z, (hx, hy) = Art(c), a.T([(-1.7, 0.1)])[0]
            z.shape([(hx - 0.2, 0.06), (hx + 0.2, 0.06), (hx + 0.2, hy), (hx - 0.2, hy)], skin, INK, 1.1)
            z.dot((hx, hy), 0.25, skin, INK, 1.1)
            drops_hill(a.sub((-0.65, 0.75)), 3, mm, 0.3)
            drops_hill(a.sub((0.95, 0.75)), 1, mm, 0.3)
        elif k == 1:
            for line in (WATER_EDGE, None):
                hill(a.sub((-0.35, 0.75)), WIDE[3] * mm, HIGH[3] * mm, 0.3, line, 3.2)
                hill(a.sub((0.76, 0.75)), WIDE[1] * mm, HIGH[1] * mm, 0.3, line, 3.2)
            a.stroke([(-0.8, 1.05), (-0.65, 1.18), (-0.5, 1.23)], "#FFFFFF", 2.8)
            a.stroke([(0.52, 1.0), (0.66, 1.08)], "#FFFFFF", 2.4)
        else:
            drops_hill(a.sub((0.1, 0.75)), 4, mm, 0.3)
