"""P7, Chapter 8, fig:wal-summary-map. One question, three answers, and the bulb of glass as a fourth case."""

from _p7 import CATION, GREY, page
from _p7_08 import GOOD
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-08-summary-map", size=(FULL, 3.4), kind="drawing",
        alt="A map. At the top the question: who can cross? Three arrows go down. Only one ion: it stops at its balance voltage. All ions but one kind: each comes to "
            "rest, Donnan. Several ions, some easier than others: only the sum is zero, Goldman. Below, the glass bulb is joined to the first by a solid "
            "arrow with the words built like, and to the third by a dashed arrow with the words looks like.")
def summary(c):
    page(c, FULL, 3.4)
    top = box(c, 6.73, 7.7, 5.0, 0.9, "Who can cross the wall?", GREY, strong=True)
    a = box(c, 2.25, 5.4, 3.9, 1.4, ["one ion only:", "it comes to rest"], CATION)
    b = box(c, 6.73, 5.4, 4.0, 1.4, ["all but the fixed charges:", "each ion at rest"], CATION)
    d = box(c, 11.2, 5.4, 3.9, 1.4, ["several, not equally:", "only the sum is zero"], CATION)
    for m in (a, b, d):
        link(c, top, m)
    e = [box(c, x, 3.2, w, 0.95, t, GOOD) for x, w, t in ((2.25, 3.9, "balance voltage"), (6.73, 4.0, "Donnan: arsinh"), (11.2, 3.9, "Goldman: one ln"))]
    for p, q in zip((a, b, d), e, strict=True):
        link(c, p, q)
    g = box(c, 6.73, 0.95, 3.6, 0.95, "bulb of glass", "#0E7490")
    link(c, g, e[0], "built like it", side=-1)
    link(c, g, e[2], "looks like it", side=1, dash="dashed")
