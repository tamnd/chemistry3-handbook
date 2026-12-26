"""O3, Chapter 2: ladder of c h."""

from _o3_02 import FIRST, first, steps
from _o3_02_draw import FULL, page, axes, IN, lines, POINT, words, figure


REVIEW = {"methane": 439, "ethane": 423, "propane": 413, "2-methylpropane": 404, "toluene": 376, "benzene": 472}


@figure("o3-02-ladder-of-c-h", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Six molecules from left to right with the energy of their first C-H bond, from the WebBook: toluene 375, "
            "2-methylpropane 400, propane 413, ethane 421, methane 440 and benzene 474 kilojoules per mole. An open mark "
            "beside each full one shows the value of a review. A dashed line at 416 is the mean of the four bonds of methane.")
def ladder_of_c_h(c):
    page(c, FULL, 2.9)
    at = axes(c, (1.5, 13.1, 1.35, 6.5), (0, 6), (360, 480), [], [360, 380, 400, 420, 440, 460, 480], "", "first C$-$H bond, kJ/mol")
    m = sum(steps()) / 4
    c.segment(at(0, m), at(6, m), color=IN, width=1.2, dash="dashed")
    words(c, 1.75, at(0, m)[1] + 0.25, "mean of methane, 416", IN, pos="right")
    for k, n in enumerate(sorted(FIRST, key=first)):
        e = first(n)
        x, y = at(k + 0.5, e)
        c.segment((x - 0.55, y), (x + 0.1, y), color=POINT, width=1.0)
        c.circle((x - 0.22, y), 0.1, fill=POINT, color=POINT, width=0.8)
        c.circle((x + 0.35, at(0, REVIEW[n])[1]), 0.1, fill="white", color=POINT, width=1.0)
        words(c, x - 0.22, y + 0.33 if k != 3 else y + 0.33, f"{e:.0f}")
        lines(c, x, 0.8, ["2-methyl-", "propane"] if n.startswith("2") else [n, ""], leading=0.4)
