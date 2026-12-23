"""A1, Chapter 1, fig:qst-tablets. The content of the tablets during one shift, and the ten that were taken at its end. Invented, with a fixed start."""

import numpy as np
from _a1 import STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RNG = np.random.default_rng(16)


def line(t):
    """The content in mg after t hours: it falls from 508 to 480, the funnel is filled after 4 hours, and it falls again."""
    return 508 - 28 * (np.asarray(t, float) % 4) / 4


T = np.linspace(0.02, 7.98, 320)
MADE = line(T) + RNG.normal(0, 1.5, T.size)
LATE = np.linspace(7.8, 7.98, 10)
TAKEN = line(LATE) + RNG.normal(0, 1.5, 10)
STRATA = [line((k + RNG.random(2000)) * 0.8) for k in range(10)]
SPREAD = np.array(STRATA).std(axis=0, ddof=1).mean()
assert abs(line(T).mean() - 494) < 0.3 and abs(TAKEN.mean() - 480) < 1.5 and 7.5 < SPREAD < 9.5 and MADE.min() > 475 and MADE.max() < 525, (SPREAD, TAKEN.mean())


@figure("a1-01-problem-tablet-line", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The content of tablets over eight hours. The points fall evenly from about 508 to about 480 milligrams in four hours, jump back to 508, and fall again. Ten red "
            "points lie close together at the end, at about 480. Two dashed lines at 475 and 525 are the limits.")
def tablets(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 8.4), (465, 530), box=(1.2, 1.05, 13.1, 5.9))
    c.text((1.4, 6.25), STRUT + "content of a tablet, mg", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=tuple(range(9)), yticks=(475, 500, 525), grid=False)
    for v in (475, 525):
        c.segment(f(0, v), f(8.2, v), color="muted", width=1.0, dash="dashed")
    for t, m in zip(T, MADE, strict=True):
        c.circle(f(t, m), 0.04, n=8, fill="#8FA9EE", color=None)
    for t, m in zip(LATE, TAKEN, strict=True):
        c.circle(f(t, m), 0.065, n=14, fill=WRONG, color="white", width=0.3)
    c.text(f(7.7, 471.0), STRUT + "the ten that were taken", pos="left", color=WRONG)
    c.arrow(f(7.72, 471.2), f(7.86, 477.8), color=WRONG, width=0.9)
    c.text(f(0.1, 525), STRUT + "5 percent up", pos="below right", color="mutedtext")
    c.text((7.0, 0.3), STRUT + "hour of the shift", color="mutedtext")
