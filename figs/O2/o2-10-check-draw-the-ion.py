"""O2, Chapter 10, fig:dir-check-ion. One drawing of the ion of toluene with E at para, and two empty places for the reader."""

from _o2 import page
from _o2_10 import GREY, arenium, same

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-10-check-draw-the-ion", size=(FULL, H), aspect="auto", kind="structure",
        alt="The ion of toluene with E and H at the place opposite CH3 and the plus on the carbon atom beside it. Two dashed empty frames follow, with double-headed arrows between them.")
def check(c):
    page(c, FULL, H)
    arenium(c, 2.0, 2.25, 4, 0, "CH3", 0.68)
    for k, x in enumerate((6.7, 11.3)):
        c.path([(x - 1.5, 0.35), (x + 1.5, 0.35), (x + 1.5, 4.1), (x - 1.5, 4.1)], color=GREY, width=0.9, dash="dashed", closed=True)
        c.text((x, 2.25), r"\Large ?", color=GREY)
        same(c, x - 2.3, 2.25, 0.7)
