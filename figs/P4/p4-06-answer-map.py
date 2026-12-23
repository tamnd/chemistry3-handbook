"""P4, Chapter 6, fig:nev-answer-map. The nine sets of the data lab on the map of fairness."""

from _p4_06 import BACK, FORWARD, FULL, GOOD, HIDDEN, NINE, SHORT, fairness, lg, page

from chb.figlib import figure

assert sum(GOOD) == 5 and sum(SHORT) == 1
SIDE = {1: "right", 2: "right", 3: "left", 4: "above", 5: "right", 6: "left", 7: "right", 8: "right", 9: "left"}


@figure("p4-06-answer-map", size=(FULL, 3.0), kind="map",
        alt="The map of fairness with the nine sets. Set 1 lies in the dark corner and has a square. The sets 2, 3, 5 and 9 lie in the shaded part and have filled dots. The sets "
            "4, 6, 7 and 8 lie above the border and have crosses.")
def answers(c):
    page(c, FULL, 3.0)
    f = fairness(c, (1.7, 0.95, 12.6, 6.8))
    for i, (k1, km, k2) in enumerate(NINE):
        p = f(lg(km / k2), lg(k1 / (km + k2)))
        if SHORT[i]:
            c.path([(p[0] - 0.13, p[1] - 0.13), (p[0] + 0.13, p[1] - 0.13), (p[0] + 0.13, p[1] + 0.13), (p[0] - 0.13, p[1] + 0.13)], closed=True, color=FORWARD, fill=FORWARD)
        elif GOOD[i]:
            c.point(p, color=HIDDEN, r=2.8)
        else:
            for s in (1, -1):
                c.segment((p[0] - 0.12, p[1] - 0.12 * s), (p[0] + 0.12, p[1] + 0.12 * s), color=BACK, width=1.6)
        c.label(p, str(i + 1), pos=SIDE[i + 1], gap=6, tick=True)
    c.text(f(-1.6, -3.4), "the steady state is good", pos="center", color=FORWARD)
    c.text(f(2.2, -3.5), "both are good", pos="center")
