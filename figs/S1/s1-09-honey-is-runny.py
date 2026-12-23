"""S1, Chapter 9, fig:grn-honey-is-runny. Honey on a plate: a heap at first, and flat after some time."""

from _s1 import Art, page, spoon, strip, tube
from _s1_09 import HONEY, HONEY_EDGE, arm, honey, plate

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-honey-is-runny", size=(FULL, 2.3), kind="drawing",
        alt="Three pictures of a plate. One: the grandfather lets honey run from a spoon, and the honey stands in a small heap. Two: the heap is lower and "
            "wider. Three: the honey lies flat on the plate.")
def honey_is_runny(c):
    page(c, FULL, 2.3)
    b = strip(c, 3, FULL, 2.3)
    for k, (w, h) in enumerate(((0.8, 0.62), (1.12, 0.34), (1.42, 0.12))):
        x0, _, x1, _ = b[k]
        p = Art(c, ((x0 + x1) / 2, 1.3))
        plate(p, 1.95)
        honey(p, w, h)
    x = (b[0][0] + b[0][2]) / 2
    Art(c).shape(tube([(x + 0.05, 3.7), (x, 2.8), (x, 1.85)], 0.3, 0.12), HONEY, HONEY_EDGE, 1.0)
    a = Art(c, (0, 0), 0.5, turn=-75)
    a.at = (x + 0.12, 3.75) - a.T((0, 3.2))[0]
    a = Art(c, (0, 0), 0.42, turn=100)
    a.at = (x + 0.1, 3.85) - a.T((0, 3.3))[0]
    spoon(a, "metal")
    arm(c, b[0], (b[0][2] + 0.7, 4.9), a.T((0, 0.9))[0])
