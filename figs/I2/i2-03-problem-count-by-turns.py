"""I2, Chapter 3, fig:cis-turns. The five kinds of turns of an octahedron, with their axes."""

import math

from _i2_03 import SMALL, mini, page, panel, sweep

from chb.figlib import FULL, figure

KINDS = (("no turn", 1, None, 0), ("a quarter", 6, (0,), 90), ("a half", 3, (0,), 180), ("a third", 8, (0, 3, 4), 120), ("a half", 6, (0, 5), 180))
HUE = "#B45309"


@figure("i2-03-problem-count-by-turns", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Five small octahedra. No turn, 1. A quarter of a turn about an axis through two corners, 6. A half turn about the same axis, 3. A third of a turn "
            "about an axis through the middles of two faces, 8. A half turn about an axis through the middles of two edges, 6. Together 24.")
def problem_count_by_turns(c):
    page(c, FULL, 1.95)
    assert sum(n for _, n, _, _ in KINDS) == 24
    for k, (words, n, through, part) in enumerate(KINDS):
        x, y = 1.42 + 2.655 * k, 2.75
        panel(c, x - 1.28, 0.1, x + 1.28, 4.85)
        if through:
            m = [sum(SMALL[i][z] for i in through) for z in (0, 1)]
            d = math.hypot(*m)
            u = (m[0] / d, m[1] / d)
            c.segment((x - 1.18 * u[0], y - 1.18 * u[1]), (x + 1.18 * u[0], y + 1.18 * u[1]), color=HUE, width=1.8, dash="dashed")
            a = math.degrees(math.atan2(u[1], u[0]))
            tip = (x + 1.18 * u[0], y + 1.18 * u[1])
            sweep(c, tip, 0.22, a - part / 2, a + part / 2, colour=HUE, width=1.4)
        mini(c, x, y, ["A"] * 6, s=0.72, r=0.14)
        c.text((x, 1.05), r"\strut " + words, gap=0)
        c.text((x, 0.5), rf"\strut\textbf{{{n}}}", gap=0)
