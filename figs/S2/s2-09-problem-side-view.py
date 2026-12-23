"""S2, Chapter 9, fig:drp-problem-side-view. Four cards: a wet spot in kitchen paper, a round hill, a flat puddle, a shape like a tear."""

from _s2 import WATER, WATER_EDGE, Art, box, cards, page, spline
from _s2_09 import BAKING, BAKING_LINE, hill

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-problem-side-view", size=(FULL, 1.55), kind="drawing",
        alt="Four cards with paper seen from the side. A: a wet spot is inside the paper, and nothing stands on it. B: a round hill of water. C: a wide flat puddle. D: a drop with a pointed top.")
def problem_side_view(c):
    page(c, FULL, 1.55)
    for k, a in enumerate(cards(c, 1.55, "ABCD")):
        assert isinstance(a, Art)
        if k == 0:
            a.shape(box(-1.3, 0.1, 1.3, 0.45, 0.08), "#FFFFFF", "#5B6472", 1.3)
            a.shape(box(-0.7, 0.13, 0.7, 0.42, 0.14), WATER, WATER_EDGE, 1.0)
            continue
        a.shape(box(-1.3, 0.2, 1.3, 0.42, 0.06), BAKING, BAKING_LINE, 1.3)
        m = a.sub((0, 0.43))
        if k == 1:
            hill(m, 1.5, 0.72)
        elif k == 2:
            hill(m, 2.3, 0.17)
        else:
            m.shape(spline([(-0.45, 0.02), (-0.68, 0.38), (-0.42, 0.85), (0, 1.6), (0.42, 0.85), (0.68, 0.38), (0.45, 0.02), (0, 0.0)]), WATER, WATER_EDGE, 1.6)
            m.stroke([(-0.42, 0.4), (-0.32, 0.7)], "#FFFFFF", 3.0)
