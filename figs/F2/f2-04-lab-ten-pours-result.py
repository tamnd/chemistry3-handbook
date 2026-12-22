"""F2, Chapter 4, fig:wei-lab-pours-result. The simulated result of the home lab: ten pours with a jug, five runs with a syringe."""

from _f2_04 import PUSH, WATER
from _f2_04_home import JUG, RUNS, TRUE, middle

from chb.figlib import WIDE, figure


@figure("f2-04-lab-ten-pours-result", size=(WIDE, 2.1), kind="graph", aspect="auto",
        alt="Two rows of dots over a line of grams from 94 to 101. Upper row: ten pours with the jug, spread from 94.8 to 99.9, with their mean at 97.4. "
            "Lower row: five runs with the syringe, all between 99.0 and 99.7, with their mean at 99.3. A dashed line stands at 99.7.")
def result(c):
    c.number_line(94, 101, 1, every=1, arrows="", over=0.3)
    c.path([(TRUE, 0), (TRUE, 3.3)], color=PUSH, width=0.9, dash="dashed")
    c.text((TRUE, 3.3), "99.7 g", pos="above", color=PUSH, gap=2)
    for y, words, v in ((2.1, "jug", JUG), (0.75, "syringe", RUNS)):
        c.segment((94, y - 0.14), (101, y - 0.14), color="light", width=0.6)
        placed = []
        for g in sorted(v):
            k = 0
            while any(abs(g - a) < 0.13 and k == b for a, b in placed):
                k += 1
            placed.append((g, k))
            c.point((g, y + 0.1 + 0.24 * k), color=WATER, r=2.8)
        m = middle(v)[0]
        c.polygon([(m, y - 0.17), (m - 0.09, y - 0.42), (m + 0.09, y - 0.42)], fill="ink", width=0.3)
        c.text((93.8, y + 0.1), words, pos="left", gap=3)
    c.text((101.3, 0), "g", pos="right", gap=3)
