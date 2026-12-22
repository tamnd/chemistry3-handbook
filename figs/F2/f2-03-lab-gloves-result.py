"""F2, Chapter 3, fig:eha-lab-gloves-result. The home lab: simulated counts of spots on the skin in five tries."""

import math
import random

from _f2_03 import GLOVE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

_r = random.Random(1)


def count(mean):
    """A count that is rare in each place (Poisson), by Knuth's way."""
    limit, k, p = math.exp(-mean), 0, 1.0
    while True:
        p *= _r.random()
        if p < limit:
            return k
        k += 1


SPOTS = [count(m) for m in (7, 5, 3, 2, 2)]        # the hand learns: the mean falls from 7 to 2
assert SPOTS == [8, 4, 5, 0, 3]                     # the numbers that the page prints
assert round(math.sqrt(SPOTS[0] + SPOTS[1] + SPOTS[3] + SPOTS[4]), 1) == 3.9 and round(9 / math.sqrt(15), 1) == 2.3


@figure("f2-03-lab-gloves-result", size=(WIDE, 2.4), kind="graph", aspect="auto",
        alt="Five points over the numbers of the tries: 8, 4, 5, 0 and 3 spots, each with a bar of the root of the count up and down. The fourth point lies on the axis.")
def result(c):
    f = ph.Frame(c, (0, 5.6), (0, 12))
    f.axes(x=r"\text{try}", y=r"\text{spots on the skin}", xticks=[1, 2, 3, 4, 5], yticks=[0, 2, 4, 6, 8, 10, 12])
    for i, n in enumerate(SPOTS, 1):
        if n:
            a, b = f(i, n - math.sqrt(n)), f(i, n + math.sqrt(n))
            c.segment(a, b, color=GLOVE, width=1.6)
        c.point(f(i, n), color=GLOVE, r=3.2)
