"""S2, Chapter 5, fig:stm-lab-spoon-steps. The lab: a spoon in the refrigerator, a breath, the white patch, the patch goes away."""

from _s2 import _s1, INK, Art, clock, floor, four, number, page, person, spoon, tube
from _s2_05 import fridge, patch

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-lab-spoon-steps", size=(FULL, 3.6), kind="story",
        alt="Four pictures. One: a spoon lies on a shelf of the open refrigerator, Grandfather stands beside it, and a clock shows half an hour. Two: Mai sits at a table and breathes "
            "on the spoon, which she holds at the end of its handle, a hand's width from her mouth. Three: the bowl of the spoon has a large white patch. Four: the patch is small.")
def lab_spoon_steps(c):
    page(c, FULL, 3.6)
    one, two, three, four_ = four(c, 3.6)
    x, y = one[0], one[1]
    floor(c, one, 0.7)
    f = Art(c, (x + 2.8, y + 0.42), 0.7)
    fridge(f)
    spoon(f.sub((2.0, 3.45), 0.42, turn=90), "metal")
    person(c, "grandfather", (x + 1.6, y + 0.35), 0.4, left=(-1.1, 2.0), right=(1.9, 3.6), look=(1.0, -0.2))
    clock(Art(c, (x + 5.72, y + 2.6), 0.62), 3, 30, sector=30)
    number(c, (x + 0.5, one[3] - 0.5), 1)
    x, y = two[0], two[1]
    a = person(c, "mai", (x + 1.75, y - 0.6), 0.72, left=None, right=None, mood="o", look=(1.0, -0.6), legs=False)
    _s1.ground(c, x, y, two[2], two[3], floor=y + 1.0, wall=None, under=_s1.TABLE)
    s = Art(c, (x + 4.75, y + 0.55), 0.68, turn=14)
    spoon(s, "metal")
    q = s.T([(0, 0.45)])[0]
    h = ((q[0] - a.at[0]) / a.s, (q[1] - a.at[1]) / a.s)
    a.shape(tube([(0.72, 3.5), (2.2, 2.35), h], 0.42, 0.34), _s1.PEOPLE["mai"]["skin"], INK, 1.2)
    a.shape(tube([(0.72, 3.5), (1.75, 2.72)], 0.56, 0.5), _s1.PEOPLE["mai"]["top"], INK, 1.2)
    a.dot(h, 0.3, _s1.PEOPLE["mai"]["skin"], INK, 1.1)
    for d in (-0.22, 0.0, 0.22):
        Art(c).stroke([a.T([(1.35, 4.5 + 0.7 * d)])[0], a.T([(2.3, 4.3 + 1.3 * d)])[0]], "#7E93A6", 1.7, soft=False)
    number(c, (x + 0.5, two[3] - 0.5), 2)
    for b, k in ((three, 1.0), (four_, 0.45)):
        m = Art(c, (b[0] + 5.55, b[1] + 0.95), 1.05, turn=62)
        spoon(m, "metal")
        patch(m, k)
