"""P1, Chapter 10, fig:lew-nitrate-three. The three drawings of the nitrate ion beside the one length that is measured."""

import numpy as np
from _p1_10 import MARK, Dots, draw

from chb.figlib import FULL, figure

P = [(np.cos(np.radians(t)), np.sin(np.radians(t))) for t in (90, 210, 330)]
ATOMS = [("N", 0, 0)] + [("O", x, y) for x, y in P]
THREE = [Dots(ATOMS, {(0, k + 1): 2 if k == d else 1 for k in range(3)}, [0] + [4 if k == d else 6 for k in range(3)]) for d in range(3)]
for t in THREE:
    assert t.electrons == 24 and t.full and sum(t.charges) == -1 and t.charge(0) == 1
A, X = 507.0, 0.245                              # refs/paul1972: sodium nitrate at 20 degrees Celsius, a in pm, and x of O
NO = A * X
assert round(NO, 1) == 124.2


@figure("p1-10-nitrate-three", size=(FULL, 1.95), panels=4, kind="structure",
        alt="Three drawings of the nitrate ion. In each one oxygen has a double bond, the two others a single bond and a minus, "
            "and nitrogen has a plus. The double bond is at another oxygen each time. In the fourth picture the three bonds are "
            "equal, 124.2 picometres, with angles of 120 degrees.")
def nitrate(*panels):
    for k, (c, d) in enumerate(zip(panels, THREE)):
        c.view(-1.45, 1.45, -1.2, 1.6)
        ang = {0: [30 if k != 2 else 150]}
        out = (90, 210, 330)
        for j in range(3):
            a = out[j]
            s = 1 if j == 1 else -1
            ang[j + 1] = [a - 55, a + 55] if j == k else [a + 85 * s, a + 3 * s, a - 79 * s, a - 126 * s]
        draw(c, d, (0, 0), bond=0.92, angles=ang)
        c.caption = f"drawing {k + 1}"
    c = panels[3]
    c.view(-1.45, 1.45, -1.2, 1.6)
    c.caption = "the ion"
    at = draw(c, Dots(ATOMS, {(0, j): 1 for j in (1, 2, 3)}), (0, 0), bond=0.92, signs=False, lone=False)
    for j in (1, 2, 3):
        u = (at[j] - at[0]) / np.hypot(*(at[j] - at[0]))
        n = np.array([-u[1], u[0]])
        c.segment(at[0] + 0.24 * u + 0.12 * n, at[j] - 0.24 * u + 0.12 * n, width=1.1, dash="dashed", color=MARK)
    c.text((0.18, 0.55), "124.2 pm", pos="right", gap=0)
