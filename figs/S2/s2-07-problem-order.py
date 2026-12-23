"""S2, Chapter 7, fig:rai-problem-order. Problem: four cards of the box in the wrong order."""

from _s2 import cards, page
from _s2_07 import JOINED, SMALL, rainbox
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-problem-order", size=(FULL, 1.45), kind="drawing",
        alt="Four cards. A: many small drops hang under the lid. B: a large drop falls. C: the lid is dry, and dashed arrows go up from the water. D: a "
            "few large drops hang under the lid.")
def problem_order(c):
    page(c, FULL, 1.45)
    states = [{"drops": SMALL}, {"drops": [d for d in JOINED if d[1] < 0.2], "falling": [(0.8, 1.2, 0.18)], "ring": -0.3}, {"arrows": (-0.9, 0.0, 0.9)}, {"drops": JOINED}]
    for a, state in zip(cards(c, 1.45, "ABCD"), states, strict=True):
        rainbox(a.sub((0, 0.1), 0.78), "cool", **state)
