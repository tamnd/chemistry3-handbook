"""O1, Chapter 11, fig:cjg-summary. The chapter on one page: two controls and one long row."""

from _o1_11 import FAR, NEAR, page, words
from _o1_ideas import box, link

from chb.figlib import FULL, figure

H = 3.3


@figure("o1-11-summary-two-controls", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A map. A row of double and single bonds leads to two boxes. First: a proton makes a cation with the charge at two places; cold gives the near product by the "
            "lower hill, warm gives the far product by the lower valley. Second: the longer the row, the smaller the step, and from about eight on a colour.")
def summary(c):
    page(c, FULL, H)
    row = box(c, 2.2, 4.2, 3.9, 1.3, ["double, single,", "double: one row"], "#0F6868", strong=True)
    cation = box(c, 7.0, 6.3, 3.4, 1.2, ["a proton comes:", "plus at two places"])
    near = box(c, 11.6, 7.45, 3.3, 1.2, ["cold: the lower", "hill, 1,2"], NEAR)
    far = box(c, 11.6, 5.3, 3.3, 1.2, ["warm: the lower", "valley, 1,4"], FAR)
    longer = box(c, 7.0, 2.1, 3.4, 1.2, ["a longer row:", "a smaller step"])
    colour = box(c, 11.6, 2.1, 3.3, 1.2, ["about 8 or more:", "a colour"], "#B45309")
    for a, b in ((row, cation), (cation, near), (cation, far), (row, longer), (longer, colour)):
        link(c, a, b)
    words(c, 0.25, 0.4, "a triple bond adds once or twice, and its end hydrogen can be taken", "mutedtext", "right")
