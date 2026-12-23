"""S2, Chapter 7, fig:rai-problem-which-box. Problem: a box with a warm lid, one with a cool lid, one without a lid."""

from _s2 import cards, page
from _s2_07 import rainbox
from _s2_steam import tag
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-problem-which-box", size=(FULL, 2.1), kind="drawing",
        alt="Three cards, each with a box of warm water. A: the lid is marked warm. B: the lid is marked cool. C: there is no lid.")
def problem_which_box(c):
    page(c, FULL, 2.1)
    for a, lid in zip(cards(c, 2.1, "ABC", per=3), ("warm", "cool", None), strict=True):
        rainbox(a.sub((0, 0.0), 0.75), lid)
        if lid:
            tag(a, (0.0, 2.25), lid)
