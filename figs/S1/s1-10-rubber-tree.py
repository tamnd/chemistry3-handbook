"""S1, Chapter 10, fig:frm-rubber-tree. White milk runs from a cut in the bark of a rubber tree into a cup. A boot is made of it."""

from _s1 import CM, Art, box, ground, page, person, spline, thing
from _s1_10 import BARK, BARK_LINE, GRASS, arrow, hat, leaf

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-rubber-tree", size=(FULL, 2.9), kind="drawing",
        alt="On the left the thick stem of a tree. A slanting cut in the bark has white milk in it, and drops fall into a cup that is tied to the stem. A "
            "worker stands beside the tree. An arrow goes to a pair of green rubber boots.")
def rubber_tree(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, 13.4, CM * 2.9 - 0.05)
    a = ground(c, *b, floor=1.3, wall="#E4F3FA", under=GRASS)
    top = CM * 2.9 - 0.07
    a.shape([(2.0, 0.8), (4.9, 0.8), (4.6, 2.0), (4.5, top), (2.4, top), (2.3, 2.0)], BARK, BARK_LINE, 1.4)
    for x in (2.75, 3.3, 3.95, 4.3):
        a.stroke([(x, 1.1), (x + 0.06, 2.0)], BARK_LINE, 0.9, soft=False)
        a.stroke([(x, 5.9), (x - 0.04, 7.0)], BARK_LINE, 0.9, soft=False)
    a.shape([(2.45, 5.55), (4.2, 4.1), (4.2, 3.75), (2.45, 5.2)], "#E9C79A", BARK_LINE, 1.2)
    a.stroke([(2.5, 5.33), (4.12, 3.95)], "#FFFFFF", 4.0, soft=False)
    a.stroke([(4.12, 3.95), (4.12, 3.55)], "#FFFFFF", 4.0, soft=False)
    a.dot((4.12, 3.25), 0.09, "#FFFFFF", "#8C93A0", 0.9)
    a.shape(spline([(3.55, 3.0), (4.7, 3.0), (4.55, 2.35), (4.3, 2.05), (3.95, 2.05), (3.7, 2.35)]), "#C9694A", "#6E2E1C", 1.3)
    a.shape(box(3.62, 2.86, 4.62, 3.05, 0.09), "#FFFFFF", "#6E2E1C", 1.1)
    a.stroke([(2.32, 2.6), (3.65, 2.62)], "#46505C", 1.8, soft=False)
    for p, r, g in (((2.4, 6.9), 1.3, 200), ((2.35, 6.4), 1.1, 165), ((4.5, 6.8), 1.3, -15), ((4.5, 6.3), 1.0, 20)):
        leaf(a, p, r, g)
    p = person(c, "forester", (6.6, 0.95), 0.72, left=(-1.5, 2.9), right=(1.1, 2.0), look=(-0.9, -0.2))
    hat(p, "forester")
    arrow(c, (7.9, 3.5), (9.0, 3.5))
    thing(Art(c, (10.1, 1.45), 1.4), "boot", "rubber")
    thing(Art(c, (11.4, 1.15), 1.4), "boot", "rubber")
