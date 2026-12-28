"""T4, Chapter 1, Section 5. Two firms on one learning curve, for the check."""

from _t4_01 import FULL, MASS, RIGHT, WRONG, comma, cost, figure, mark, page, plot, says, words

H = 2.75


@figure("t4-01-check-second-plant", size=(FULL, H), kind="graph", aspect="auto",
        alt="A falling straight line on paper with equal factors. The mark of firm Y stands at unit 1 on the top left, the mark of firm X at unit 1000 on the bottom right. The cost axis has no numbers, and a question mark stands between the two heights.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.6, 9.2, 5.9), (1, 2000), (7, 130), (1, 10, 100, 1000), (), "units made so far", "cost of one unit", factors=True)
    c.segment(at(1, cost(1)), at(1800, cost(1800)), color=MASS, width=1.8)
    p, q = at(1, cost(1)), at(1000, cost(1000))
    mark(c, *p, WRONG, 0.12)
    mark(c, *q, RIGHT, 0.12)
    words(c, p[0] + 0.3, p[1] + 0.28, "Y makes its first unit", pos="right", colour=WRONG)
    words(c, q[0] + 0.1, q[1] - 0.45, "X", colour=RIGHT)
    c.segment(p, (10.2, p[1]), color=WRONG, width=0.8, dash="dashed")
    c.segment(q, (10.2, q[1]), color=RIGHT, width=0.8, dash="dashed")
    c.path([(10.0, q[1] + 0.05), (10.0, p[1] - 0.05)], arrow="<->", width=1.2)
    words(c, 10.3, (p[1] + q[1]) / 2, ["how many", "times as much?"], pos="right")
    says(c, 13.2, 0.3, "model: each doubling leaves 80 percent")
