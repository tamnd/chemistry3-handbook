"""T4, Chapter 14, fig:rtk-lab-count-by-decade. The answer of the data lab: accidents in each decade, and how many decades had 0, 1, 2, 3, 4, 5 against the rule."""

from _t4_14 import FULL, LINE, MARK, MASS, chance, decades, figure, graph, layer, page, rect, words


@figure("t4-14-lab-count-by-decade", size=(FULL, 2.7), kind="graph",
        alt="Left, accidents in the ten decades from 1921 to 2020: 3, 0, 3, 1, 1, 1, 0, 3, 5, 3. Right, how many decades had 0, 1, 2, 3, 4 and 5 accidents: 2, 3, 0, 4, 0, 1. Dots show what the rule for rare events expects with the mean of 2: 1.4, 2.7, 2.7, 1.8, 0.9, 0.4.")
def views(c):
    page(c, FULL, 2.7)
    f = graph(c, (0.9, 1.25, 7.3, 5.6), (-0.6, 9.6), (0, 6), [], [0, 2, 4, 6], "first year of the decade", "accidents with deaths")
    for i, n in enumerate(decades()):
        p, q = f(i - 0.38, 0), f(i + 0.38, max(n, 0.02))
        rect(c, p[0], p[1], q[0], q[1], colour=MASS, fill=MASS, k=0.5)
        if i % 2 == 0:
            words(c, f(i, 0)[0], 0.95, str(1921 + 10 * i))
    f = graph(c, (8.5, 1.25, 13.2, 5.6), (-0.6, 5.6), (0, 6), [0, 1, 2, 3, 4, 5], [0, 2, 4, 6], "accidents in one decade", "how many decades")
    ten = decades()
    for k in range(6):
        p, q = f(k - 0.38, 0), f(k + 0.38, max(ten.count(k), 0.02))
        rect(c, p[0], p[1], q[0], q[1], colour=MASS, fill=MASS, k=0.5)
        d = f(k, 10 * chance(k, 2))
        c.circle((d[0], d[1]), 0.1, color=LINE, width=1.2, fill="#FFFFFF", layer=MARK)
    words(c, 13.3, 5.4, "circles: the rule", pos="left", colour=LINE)
