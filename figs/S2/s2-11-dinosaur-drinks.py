"""S2, Chapter 11, fig:jrn-dinosaur-drinks. The opening: a dinosaur drinks from a lake, and Mai drinks at dinner."""

from _s2 import INK, MAIN, SKY, TABLE, Art, _s1, box, cloud, ground, page, person, spline, the_sun, tube
from _s2_11 import SEA, SEA_EDGE, cup, dino

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-dinosaur-drinks", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures. The large one: long ago a dinosaur with a long neck stands beside a lake and bends its head down to the water. Tall ferns and "
            "hills are behind it. The small one: Mai sits at a table and holds a glass of water.")
def dinosaur_drinks(c):
    page(c, FULL, 3.0)
    h = 2.54 * 3.0 - 0.05
    a = ground(c, 0.05, 0.05, 9.0, h, floor=2.3, wall=SKY, under="#A9C98B")
    a.shape(spline([(0.6, 2.3), (1.6, 3.7), (2.9, 4.1), (4.3, 3.1), (5.6, 3.6), (7.2, 4.4), (8.4, 3.0), (8.7, 2.3), (4.5, 2.25)]), "#C5DBB0", "#8FB077", 1.0)
    the_sun(Art(c, (8.0, h - 1.1), 0.75))
    cloud(Art(c, (2.2, 5.7), 0.95))
    for x, y, s in ((1.05, 2.1, 1.1), (1.95, 2.3, 0.75)):
        f = Art(c, (x, y), s)
        f.shape(tube([(0, 0), (0.05, 1.0), (0.0, 1.7)], 0.2, 0.12), "#8A5A34", INK, 1.0)
        for u, v in ((-0.75, 1.75), (-0.5, 2.15), (0.0, 2.35), (0.5, 2.15), (0.75, 1.75)):
            f.shape(spline([(0, 1.62), (0.6 * u + 0.08, 0.55 * v + 0.95), (u, v), (0.6 * u - 0.08, 0.55 * v + 0.7)]), "#5E9B4C", "#2F6B2E", 1.0)
    a.shape(spline([(5.6, 0.9), (6.4, 1.55), (7.9, 1.75), (8.6, 1.6), (8.75, 0.95), (8.5, 0.4), (7.4, 0.3), (6.0, 0.45)]), SEA, SEA_EDGE, 1.2)
    a.stroke([(6.7, 1.0), (7.1, 1.08), (7.6, 0.98)], "#CFEBF8", 1.8)
    a.stroke([(7.7, 1.4), (8.0, 1.44), (8.35, 1.36)], "#CFEBF8", 1.8)
    dino(Art(c, (3.9, 1.55), 0.72))
    c.path(box(0.05, 0.05, 9.0, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    b = (9.3, 0.05, 13.4, h)
    ground(c, *b)
    p = person(c, "mai", (11.35, 1.15), 0.72, left=None, right=None, look=(0, -0.6), legs=False)
    cup(p.sub((0, 1.75)), 0.65)
    for k in (-1, 1):
        _s1._arm(p, "mai", (0.72 * k, 3.62), (0.62 * k, 2.45), k)
    ground(c, *b, floor=2.3, wall=None, under=TABLE)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
