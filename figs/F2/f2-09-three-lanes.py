"""F2, Chapter 9, fig:tlc-three-lanes. The starting substance, both on one spot, and the mixture after half an hour."""

from _f2_09_course import HIGH, LOW, dark, share
from _f2_09_plate import page, plate

from chb.figlib import WIDE, figure


@figure("f2-09-three-lanes", size=(WIDE, 2.7), kind="apparatus",
        alt="A plate with three lanes. S has one dark spot at the upper height. M has a paler spot at the same height and a dark one below it. B has both, and its upper spot is the darkest.")
def three_lanes(c):
    page(c, WIDE, 2.7)
    x = share(30)
    p = plate(c, (3.4, 0.35), 0.083, w=46, lanes=(9, 23, 37), names=("S", "B", "M"), size="normalsize",
              spots=[(9, HIGH, 1.0), (23, HIGH, 1.0), (37, HIGH, dark(x)), (23, LOW, dark(1 - x)), (37, LOW, dark(1 - x))])
    for y, words in ((52, "front"), (0, "start line")):
        c.segment(p(46, y), (7.65, p(0, y)[1]), color="muted", width=0.6)
        c.text((7.7, p(0, y)[1]), words, pos="right", gap=0, size="footnotesize")
    for y, words in ((HIGH, ("the starting", "substance")), (LOW, ("something new",))):
        c.segment(p(41, y), (7.65, p(0, y)[1]), color="muted", width=0.6)
        for i, w in enumerate(words):
            c.text((7.7, p(0, y)[1] + 0.19 * (len(words) - 1) - 0.38 * i), w, pos="right", gap=0, size="footnotesize")
    for y, words in ((-4.5, ("S: from the bottle", "B: both on one spot", "M: from the flask")),):
        for i, w in enumerate(words):
            c.text((3.1, 4.6 - 0.45 * i), r"\strut " + w, pos="left", gap=0, size="footnotesize")
