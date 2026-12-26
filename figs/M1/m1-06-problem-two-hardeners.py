"""M1, Chapter 6, fig:gel-problem-two-hardeners. Two amines."""

import math

from _m1_06 import page, panel, words

from chb.figlib import FULL, figure


@figure("m1-06-problem-two-hardeners", size=(FULL, 1.7), kind="structure",
        alt="Two skeletal formulas. V has two carbon atoms between two NH2 groups. W is the same molecule, but at each nitrogen atom one hydrogen atom is replaced by a methyl group.")
def problem_two_hardeners(c):
    page(c, FULL, 1.7)
    BLUE = "#1857C4"
    for k, n in enumerate((4, 6)):
        x = 3.4 + 6.65 * k
        panel(c, x - 3.2, 0.2, x + 3.2, 4.1)
        words(c, x - 2.85, 3.65, "VW"[k])
        at = [(x + 0.8 * (j - (n - 1) / 2), 2.05 + (0.23 if j % 2 else -0.23)) for j in range(n)]
        hetero = {0: r"\mathrm{H_2N}", 3: r"\mathrm{NH_2}"} if n == 4 else {1: r"\mathrm{N}", 4: r"\mathrm{N}"}
        for j in range(n - 1):
            p, q = at[j], at[j + 1]
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            a, b = (0.26 / d if j in hetero else 0), (0.26 / d if j + 1 in hetero else 0)
            c.segment((p[0] + a * (q[0] - p[0]), p[1] + a * (q[1] - p[1])), (q[0] - b * (q[0] - p[0]), q[1] - b * (q[1] - p[1])), color="ink", width=1.2)
        for j, t in hetero.items():
            c.label((at[j][0] + ((-0.2 if j == 0 else 0.2) if n == 4 else 0), at[j][1]), t, pos="center", color=BLUE)
            if n == 6:
                c.label((at[j][0], at[j][1] + (0.38 if j % 2 else -0.38)), r"\mathrm{H}", pos="center", color=BLUE)
