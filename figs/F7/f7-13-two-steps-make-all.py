"""F7, Chapter 13, fig:wlp-two-steps. Three pairs of steps and the points that they reach."""

import numpy as np
from _f7_13 import STEP, TURN, grey_net, page, points

from chb.figlib import FULL, figure


@figure("f7-13-two-steps-make-all", size=(FULL, 2.2), kind="drawing",
        alt="The same lattice three times with a pair of steps in red. The first two pairs reach each point. The third pair reaches only every second point, and the others are open rings.")
def f(c):
    page(c, FULL, 2.2)
    A = 0.78 * np.array([[1.0, 0.36], [0.0, 0.86]])
    for k, (p, q) in enumerate((((1, 0), (0, 1)), ((1, 1), (0, 1)), ((1, 1), (1, -1)))):
        x = 0.15 + 4.48 * k
        box, o = (x, 0.75, x + 4.2, 5.45), (x + 2.1, 2.9)
        M = np.array([p, q]).T
        grey_net(c, A @ M, box, o)
        many = abs(round(np.linalg.det(M)))
        for n, at in points(A, box, o):
            w = np.linalg.solve(M, np.array(n))
            got = np.allclose(w, np.round(w))
            c.circle(at, 0.075, color=TURN if got else "muted", fill=TURN if got else "white", width=1.0)
        for s, name in ((p, "a"), (q, "b")):
            end = tuple(np.array(o) + A @ np.array(s))
            c.arrow(o, end, color=STEP, width=2.0)
        c.text((x + 2.1, 0.32), "all points" if many == 1 else "every second point is missed", size="small")
