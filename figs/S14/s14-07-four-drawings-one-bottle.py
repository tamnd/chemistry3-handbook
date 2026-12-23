"""S14, Chapter 7, fig:rng-four-drawings. Four drawings of one molecule and one bottle."""

from _s14 import page
from _s14_07 import CHAIR, bottle, ring

from chb.figlib import FULL, figure, models


@figure("s14-07-four-drawings-one-bottle", size=(FULL, 1.75), kind="structure",
        alt="Four drawings with the letters A to D round one closed bottle with the label C6H6. A: a ring of six with three double lines. B: the same "
            "ring with the double lines at the three other sides. C: a ring of six that is bent like a chair. D: a ring of six with a circle in it.")
def four(c):
    page(c, FULL, 1.75)
    y = 2.35
    for x, name in ((1.35, "A"), (4.05, "B"), (9.4, "C"), (12.1, "D")):
        c.text((x, 0.45), name)
    ring(c, (1.35, y), 1.05, double="a")
    ring(c, (4.05, y), 1.05, double="b")
    p = [models._place(q, turn=18, tilt=20, at=(9.4, y), scale=0.8)[0] for q in CHAIR]
    c.polygon(p, width=1.3)
    ring(c, (12.1, y), 1.05, circle=True)
    bottle(c, 6.73, 0.75, 1.7, 3.2, word=r"\mathrm{C_6H_6}")
