"""S2, Chapter 4, fig:boa-lab-line-steps-2. Steps 4 to 8 of the lab."""

from _s2 import INK, TABLE, Art, box, clock, four, ground, page, person
from _s2_04 import basin, cup, floating, ice, reach

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-lab-line-steps-2", size=(FULL, 3.6), kind="drawing",
        alt="Four pictures. One: Mai looks from the side at the cup; the ice stands over the paper tape and has a small hill. Two: the cup "
            "waits on a high shelf beside a clock, and Mai and the grandfather read a book. Three: the grandfather lays the block of ice on "
            "the water in a clear bowl. Four: Mai looks from the side, and only a little of the ice is over the water.")
def lab_line_steps_2(c):
    page(c, FULL, 3.6)
    b1, b2, b3, b4 = four(c, 3.6)

    def scene(b, k, who, x, dy, s, **arms):
        p = person(c, who, (b[0] + x, b[1] + dy), s, look=(-1.0, -0.8), legs=False, **arms)
        ground(c, *b, floor=b[1] + 1.1, wall=None, under=TABLE)
        return p

    scene(b1, 1, "mai", 4.9, -0.85, 0.62, left=None, right=None)
    cup(Art(c, (b1[0] + 2.2, b1[1] + 0.6), 1.45), 1.31, True, 1.2, tape=True)
    a = Art(c)
    a.shape(box(b2[0] + 1.1, b2[1] + 1.95, b2[0] + 3.45, b2[1] + 2.13, 0.04), "#DDAE74", "#7A4B22", 1.2)
    cup(Art(c, (b2[0] + 1.75, b2[1] + 2.13), 0.68), 1.31, True, 1.2, tape=True)
    clock(Art(c, (b2[0] + 2.85, b2[1] + 2.68), 0.52), 10, 15, sector=15)
    person(c, "grandfather", (b2[0] + 5.35, b2[1] - 0.75), 0.42, left=None, right=(1.0, 2.6), look=(-0.7, -1.0), legs=False)
    person(c, "mai", (b2[0] + 3.75, b2[1] - 0.45), 0.46, left=(-0.9, 2.4), right=None, look=(0.7, -1.0), legs=False)
    a.shape([(b2[0] + 4.5, b2[1] + 0.75), (b2[0] + 3.55, b2[1] + 0.95), (b2[0] + 3.55, b2[1] + 0.12), (b2[0] + 4.5, b2[1] + 0.05), (b2[0] + 5.45, b2[1] + 0.12), (b2[0] + 5.45, b2[1] + 0.95)], "#D8392F", INK, 1.4)
    a.stroke([(b2[0] + 4.5, b2[1] + 0.75), (b2[0] + 4.5, b2[1] + 0.05)], INK, 1.4, soft=False)
    g = scene(b3, 3, "grandfather", 4.6, -0.75, 0.56, left=None, right=None)
    basin(Art(c, (b3[0] + 2.35, b3[1] + 0.5), 1.0), 1.75, 1.5, 1.05)
    ice(Art(c), b3[0] + 1.6, b3[1] + 1.95, b3[0] + 3.0, b3[1] + 2.85, taper=0.15)
    reach(g, "grandfather", -1, (b3[0] + 3.0, b3[1] + 2.5))
    scene(b4, 4, "mai", 5.2, -0.95, 0.62, left=None, right=None)
    basin(Art(c, (b4[0] + 2.35, b4[1] + 0.5), 1.0), 1.75, 1.5, 1.15, lambda q: ice(q, *floating(0, 1.4, 0.9, 1.15), taper=0.15))
    for b in (b1, b2, b3, b4):
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
