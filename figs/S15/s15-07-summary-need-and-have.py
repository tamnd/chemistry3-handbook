"""S15, Chapter 7, fig:run-summary. The way through a sum with two masses: moles, need, compare, made, left, and the check."""

from _s15 import COUNTS, MARK, box, link, page

from chb.figlib import FULL, figure


@figure("s15-07-summary-need-and-have", size=(FULL, 2.7), kind="map",
        alt="A map of boxes. Two masses, divided by M, give the moles of A and of B. They lead to the question: how much B does all of A need? This is compared with what is there. "
            "Less is there: B runs out. More is there: A runs out. Both lead to made and left, and to the check that made and left have the mass that went in.")
def f(c):
    page(c, FULL, 2.7)
    a = box(c, 2.2, 6.1, 3.9, 0.95, "moles of A and of B")
    b = box(c, 8.9, 6.1, 5.6, 0.95, "How much B does all of A need?", colour=COUNTS, strong=True)
    p = box(c, 3.6, 3.85, 4.6, 1.2, ["less B is there:", "B runs out"])
    q = box(c, 9.9, 3.85, 4.6, 1.2, ["more B is there:", "A runs out"])
    m = box(c, 3.6, 1.75, 4.6, 0.95, "made: from what ran out", colour=MARK, strong=True)
    r = box(c, 9.9, 1.75, 5.2, 0.95, "left: what is there minus used", colour=MARK, strong=True)
    link(c, a, b)
    link(c, b, p)
    link(c, b, q)
    link(c, p, m)
    link(c, q, r)
    link(c, p, r)
    link(c, q, m)
    c.text((6.73, 0.5), "check: the mass that is made and the mass that is left are the mass that went in", color=MARK)
