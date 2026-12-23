"""O1, Chapter 2, fig:drw-step. Two pairs of chains side by side, and the step of the boiling point for each new CH2."""

import numpy as np
from _o1_02 import FAMILY, STRUT, Graph, boiling, page, tint, zigzag
from chb.figlib import FULL, figure

H = 2.6
B = boiling()["alkane"]
STEPS = {n: B[n + 1] - B[n] for n in range(2, 12)}


@figure("o1-02-step-of-ch2", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, two pairs of zigzag chains, of 4 and of 5 carbon atoms, each pair with a band of contact between them; the longer pair has a "
            "longer band. Right, bars for the step of the boiling point for each new CH2: 47 degrees after ethane, 36 after butane, and 21 at the end.")
def step_of_ch2(c):
    page(c, FULL, H)
    b = 0.8
    for y, n in ((5.0, 4), (2.2, 5)):
        for up, dy in ((True, 0.0), (True, -0.85)):
            c.path(zigzag((0.7, y + dy), n, b, up), color="ink", width=1.2)
        w = (n - 1) * b * 0.866
        c.rounded_rect(0.7 - 0.12, y - 0.42, 0.7 + w + 0.12, y - 0.03, 0.12, fill=tint("#B45309", 0.72), color=None)
        c.text((0.7 + (4 * b * 0.866) + 0.45, y - 0.2), STRUT + f"{n} C", pos="right", gap=0)
    x = 0.7 + 3 * b * 0.866
    c.polygon([(x + 0.12, 1.78), (x + b * 0.866 + 0.12, 1.78), (x + b * 0.866 + 0.12, 2.17), (x + 0.12, 2.17)], fill="#B45309", color=None)
    c.text((x + 0.5, 0.75), STRUT + "one more place of contact", color="#B45309")
    g = Graph(c, 6.7, 1.1, 6.5, 4.75, (1.3, 11.7), (0, 50)).ticks(range(2, 12), (0, 10, 20, 30, 40, 50), "carbon atoms before the step", "step in °C")
    for n, s in STEPS.items():
        p, q = g.at(n - 0.32, 0), g.at(n + 0.32, s)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=FAMILY["alkane"], color=None)
    assert np.isclose(STEPS[2], 46.5, atol=0.06) and np.isclose(STEPS[11], 21.0, atol=0.06), STEPS
