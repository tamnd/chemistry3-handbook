"""P8, Chapter 10, fig:stl-ladder. Four counts of Perrin on a halving scale."""

import math

from _p8_10 import BLUE, ORANGE, STRUT, Paper, dot, grains, page, rows, says

from chb.figlib import figure


@figure("p8-10-ladder-of-perrin", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="The height from 0 to 100 µm goes up, and the number of grains goes to the right on a scale that halves with each line. Four measured dots with 100, 47, 22.6 and 12 grains lie on one straight line.")
def ladder_of_perrin(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (2.0, 11.0), (1.4, 6.5), (8, 110), (0, 105), xlog=True)
    p.bottom([12.5, 25, 50, 100], "grains in the field of view", ["12.5", "25", "50", "100"], grid=True)
    p.left([0, 25, 50, 75, 100], "height, µm", grid=True)
    data = [(float(r["level_um"]), float(r["grains"])) for r in rows("P1/perrin-1909/extract/levels.csv") if r["series"] == "gamboge-2"]
    xs, ys = [z for z, _ in data], [math.log(n) for _, n in data]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    k = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    assert abs(math.log(2) / -k - 29.3) < 0.15
    a, b = (p.at(math.exp(my + k * (z - mx)), z) for z in (0, 102))
    c.segment(a, b, color=ORANGE, width=1.6)
    for z, n in data:
        dot(c, p.at(n, z), "dot", BLUE, 0.13)
    c.text((p.at(26, 0)[0], p.at(10, 71)[1]), STRUT + "our line: half as many every 29 µm", pos="right", color=ORANGE, gap=0)
    c.text((p.at(12, 0)[0] - 0.05, p.at(10, 84)[1]), STRUT + "12", pos="center", color=BLUE, gap=0)
    c.text((p.at(100, 0)[0] - 0.55, p.at(10, 3)[1]), STRUT + "100", pos="left", color=BLUE, gap=0)
    says(c, 13.2, 7.2, "measured by Perrin, line by us")
