"""S2, Chapter 1, fig:pud-problem-which-first. Three equal wet towels: folded, in a heap, spread out."""

from _s2 import cards, page
from _s2_01 import cloths

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-problem-which-first", size=(FULL, 1.9), kind="drawing",
        alt="Three cards with the same wet yellow towel. A: folded four times. B: in a heap. C: spread out on a rail.")
def problem_which_first(c):
    page(c, FULL, 1.9)
    for a, kind in zip(cards(c, 1.9, "ABC", 3), ("fold", "heap", "open"), strict=True):
        cloths(a.sub((0, 0.0 if kind == "open" else 0.3)), kind)
