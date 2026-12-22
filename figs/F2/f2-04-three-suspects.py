"""F2, Chapter 4, fig:wei-three-suspects. Four rows of ten simulated pours: the faults are taken out one after the other."""

from collections import Counter

from _f2_04 import PUSH, WATER
from _f2_04_judge import ROWS, middle

from chb.figlib import FULL, figure

assert [round(middle(v)[0], 1) for _, v in ROWS] == [97.2, 97.4, 97.4, 100]
assert [round(middle(v)[1], 1) for _, v in ROWS] == [2.7, 1.6, 1.0, 0]


@figure("f2-04-three-suspects", size=(FULL, 3.2), kind="graph", aspect="auto",
        alt="Four rows of ten dots over a line of grams. First row: the ten pours of the opening, from 93 to 101. Second row, with a level eye and a card: from "
            "95 to 100. Third row, with a dropper for the last drops as well: from 96 to 99. The middle stays near 97 in all three. Fourth row, with a "
            "volumetric flask: all ten dots at 100.")
def three_suspects(c):
    c.number_line(92, 103, 1, every=2, arrows="", over=0.3)
    c.path([(99.8, 0), (99.8, 6.5)], color=PUSH, width=0.8, dash="dashed")
    c.text((99.8, 6.5), "100 mL of water", pos="above", color=PUSH, gap=2)
    for i, (words, v) in enumerate(ROWS):
        y = 5.2 - 1.55 * i
        c.segment((92, y - 0.12), (103, y - 0.12), color="light", width=0.6)
        for g, n in Counter(v).items():
            for k in range(n):
                c.point((g + (0.16 * (k // 5) if n > 5 else 0), y + 0.1 + 0.21 * (k % 5)), color=WATER, r=2.6)
        m = middle(v)[0]
        c.polygon([(m, y - 0.14), (m - 0.13, y - 0.36), (m + 0.13, y - 0.36)], fill="ink", width=0.3)
        c.text((91.7, y + 0.1), words, pos="left", gap=3)
    c.text((103.4, 0), "g", pos="right", gap=3)
