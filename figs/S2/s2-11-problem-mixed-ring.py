"""S2, Chapter 11, fig:jrn-problem-mixed-ring. Problem: five pictures of the way of a drop in the wrong order."""

from _s2 import cards, page
from _s2_11 import scene

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-problem-mixed-ring", size=(FULL, 1.55), kind="drawing",
        alt="Five cards with letters. A: the Sun shines on the sea, and dashed arrows go up from the water. B: rain falls from a grey cloud. C: the sea "
            "with a small red ship. D: a river runs down between green banks. E: a white cloud.")
def problem_mixed_ring(c):
    page(c, FULL, 1.55)
    for a, name in zip(cards(c, 1.55, list("ABCDE"), per=5), ("up", "rain", "sea", "river", "cloud"), strict=True):
        scene(a, name)
