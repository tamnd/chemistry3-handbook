"""M1, Chapter 6, fig:gel-partner-with-two-ends. From knot to knot over a partner."""

from _m1_06 import MARK, ONE, TWO, arm, page, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-partner-with-two-ends", size=(FULL, 2.2), kind="drawing",
        alt="A knot with three arms at the left, a short partner with two ends in the middle, and a second knot at the right, joined by two links. The first link has the letter p and the second one s times p. From the second knot two more arms lead on.")
def partner_with_two_ends(c):
    page(c, FULL, 2.2)
    a, b = (2.6, 2.7), (9.3, 2.7)
    c.segment(a, b, color="ink", width=1.6)
    for q in (120, 240):
        arm(c, a, q, 1.1, width=1.4)
    for q in (60, -60):
        arm(c, b, q, 1.1, width=1.4)
    unit(c, a, 0.24)
    unit(c, b, 0.24)
    c.segment((4.9, 2.7), (7.0, 2.7), color=TWO, width=4.5)
    for x in (4.75, 7.15):
        c.circle((x, 2.7), 0.17, fill="white", color=TWO, width=1.5, layer=MARK)
    c.label((3.75, 3.15), "p", pos="center")
    c.label((8.2, 3.15), r"s\,p", pos="center")
    words(c, 2.6, 0.95, "knot", ONE)
    words(c, 5.95, 2.05, "partner with two arms", TWO)
    words(c, 9.3, 0.95, "next knot", ONE)
    c.label((5.95, 4.35), r"\text{chance from knot to knot: } p \times s\,p = s\,p^2", pos="center")
    words(c, 11.75, 2.7, "2 ways lead on")
