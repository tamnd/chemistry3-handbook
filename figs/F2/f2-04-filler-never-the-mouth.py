"""F2, Chapter 4, fig:wei-filler. A rubber bulb fills a pipette: press, put on, let go."""

from _f2_04 import PUSH, WATER
from _f2_04_pipette import bulb, glass, outline, pipette

from chb.figlib import FULL, figure

SHAPE = outline(low=6, body=5, high=7)
TOP, MARK = 18.0, 13.5


@figure("f2-04-filler-never-the-mouth", size=(FULL, 3.0), panels=3, kind="apparatus",
        alt="Three steps with a rubber bulb and a pipette that stands in water. A: the bulb is pressed flat, away from the pipette. B: the flat bulb sits on "
            "the pipette. C: the bulb opens again, and the water climbs a little above the ring.")
def filler(a, b, d):
    for c, cap in ((a, "press the air out"), (b, "put it on"), (d, "let go slowly")):
        c.view(-8, 8, -1, 25.5)
        glass(c, 0, -0.6, 7.6, 6.6, 4.4)
        c.caption = cap
    pipette(a, (0, 0.4), level=4.0 - 0.4, mark=MARK, shape=SHAPE)
    bulb(a, (0, TOP + 2.4), squeezed=True)
    for x, s in ((-3.9, 1), (3.9, -1)):
        a.path([(x, 23), (x + 2.6 * s, 23)], color=PUSH, width=1.2, arrow="->")
    pipette(b, (0, 0.4), level=4.0 - 0.4, mark=MARK, shape=SHAPE)
    bulb(b, (0, TOP + 0.6), squeezed=True)
    b.path([(2.6, 23), (2.6, 19.4)], width=1.0, arrow="->")
    pipette(d, (0, 0.4), level=14.6, mark=MARK, shape=SHAPE)
    bulb(d, (0, TOP + 0.6))
    d.path([(2.4, 8), (2.4, 14.6)], color=WATER, width=1.2, arrow="->")
    d.text((-0.8, MARK + 0.4), "ring", pos="left", gap=3)
