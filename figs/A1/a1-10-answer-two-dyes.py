"""A1, Chapter 10, fig:bee-answer-two-dyes. Each reading allows all mixtures on one line; both readings leave one mixture."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

E = np.array([[15.2, 5.60], [0.533, 5.07]])
A = np.array([0.336, 0.187])
CR, CO = np.linalg.solve(E, A)
assert f"{CR:.5f}" == "0.00886" and f"{CO:.4f}" == "0.0360" and f"{A[0] / E[0, 0]:.4f}" == "0.0221"


@figure("a1-10-answer-two-dyes", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Cobalt against chromium, in mmol/L. The line for 400 nm falls steeply from 60 on the cobalt axis to 22.1 on the chromium axis. The line for 505 nm is nearly flat, near 36. "
            "They cross at 8.86 mmol/L of chromium and 36.0 mmol/L of cobalt.")
def cross(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 25), (0, 65), box=(1.0, 1.35, W - 0.3, 7.0))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25), xticklabels=("0", "5", "10", "15", "20", "25"), yticks=(0, 20, 40, 60), yticklabels=("0", "20", "40", "60"), grid=True)
    x = np.array([0, 1000 * A[0] / E[0, 0]])
    f.curve((x, (1000 * A[0] - E[0, 0] * x) / E[0, 1]), color=ANALYTE, width=2.0)
    x = np.array([0, 25.0])
    f.curve((x, (1000 * A[1] - E[1, 0] * x) / E[1, 1]), color=TITRANT, width=2.0)
    p = f(1000 * CR, 1000 * CO)
    c.circle(p, 0.14, fill="ink", color=None)
    c.text((p[0] + 0.25, p[1] + 0.5), STRUT + "8.86 and 36.0", pos="right")
    c.text(f(4.5, 52), STRUT + "reading at 400 nm", pos="right", color=ANALYTE)
    c.text(f(24.5, 29), STRUT + "reading at 505 nm", pos="left", color=TITRANT)
    q = f(1000 * A[0] / E[0, 0], 0)
    c.circle(q, 0.11, fill=ANALYTE, color=None)
    c.text((q[0] - 0.05, q[1] + 1.15), STRUT + "\u201call chromium\u201d", color=ANALYTE)
    c.arrow((q[0], q[1] + 0.85), (q[0], q[1] + 0.2), color=ANALYTE, width=0.9)
    c.text((W - 0.3, 0.35), STRUT + "chromium in mmol/L", pos="left", color="mutedtext")
    c.text((0.15, 7.45), STRUT + "cobalt in mmol/L", pos="right", color="mutedtext")
