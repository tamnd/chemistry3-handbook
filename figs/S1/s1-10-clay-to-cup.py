"""S1, Chapter 10, fig:frm-clay-to-cup. Wet clay, a wheel with a worker, and a cup from the oven."""

from _s1 import Art, box, oval, page, person, strip, tube
from _s1_10 import clay, floor, hat, rawcup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-clay-to-cup", size=(FULL, 2.6), kind="story",
        alt="Three pictures. One: a lump of wet brown clay. Two: a worker makes a cup of clay on a wheel that turns. Three: a brown cup with a handle.")
def clay_to_cup(c):
    page(c, FULL, 2.6)
    b1, b2, b3 = strip(c, 3, FULL, 2.6)
    for b in (b1, b2, b3):
        floor(c, b, 1.3)
    clay(Art(c, ((b1[0] + b1[2]) / 2, 0.95), 1.0), 1.5)
    x = (b2[0] + b2[2]) / 2
    p = person(c, "maker", (x + 0.1, 1.0), 0.62, left=(-0.95, 3.05), right=(0.95, 3.05), look=(0, -0.9))
    hat(p, "maker")
    q = Art(c, (x + 0.1, 0.55))
    q.shape(box(-0.22, 0.0, 0.22, 1.5, 0.05), "#7C8AA0", "#46505C", 1.2)
    q.shape(box(-0.75, 0.0, 0.75, 0.22, 0.08), "#7C8AA0", "#46505C", 1.2)
    q.shape(oval((0, 1.5), 1.05, 0.24, n=60), "#C9D2DE", "#46505C", 1.3)
    rawcup(q.sub((0, 1.5), 0.72))
    for h in (-0.95, 0.95):
        p.dot((h, 3.05), 0.24, "#F4CFA6", width=1.1)
    q.stroke([(-1.25, 1.35), (-0.6, 1.08), (0.4, 1.05)], "#2B2B33", 1.6)
    q.shape([(0.75, 1.1), (0.35, 0.93), (0.35, 1.2)], "#2B2B33", None)
    q = Art(c, ((b3[0] + b3[2]) / 2 - 0.2, 0.95), 1.7)
    q.shape(tube([(0.62, 1.3), (1.12, 1.25), (1.1, 0.65), (0.55, 0.5)], 0.2), "#C9825F", "#6E3F2B", 1.2)
    rawcup(q, fill="#C9825F")
