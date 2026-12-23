"""S15, Chapter 8, fig:yld-promised-bar. The promise as a dashed bar, filled with what is made, over a line of percent."""

from _s15 import MARK, page
from _s15_08 import MADE, rect

from chb.figlib import FULL, figure

X = lambda p: 1.3 + 0.108 * p                      # cm on the page for a percent
assert f"{50.4 / 56.0:.3f}" == "0.900"


@figure("s15-08-promised-bar", size=(FULL, 1.45), kind="graph",
        alt="A dashed bar is the promise, 56.0 kg. A filled bar in it is what is made, 50.4 kg. Under it runs a line from 0 to 100 percent. The filled bar ends at 90 percent.")
def f(c):
    page(c, FULL, 1.45)
    rect(c, X(0), 1.3, X(100), 2.4, dash="dashed")
    rect(c, X(0), 1.3, X(90), 2.4, MADE)
    c.text((X(45), 1.85), "made: 50.4 kg", size="large")
    for a, b in ((X(38), X(0)), (X(62), X(100))):
        c.arrow((a, 2.8), (b, 2.8), width=0.9)
    c.text((X(50), 2.8), "promised: 56.0 kg")
    c.segment((X(0), 1.0), (X(100), 1.0), width=1.0)
    for p in range(0, 101, 10):
        c.segment((X(p), 0.9), (X(p), 1.1), width=0.8)
        c.text((X(p), 0.8), str(p), pos="below", gap=1, color=MARK if p == 90 else "ink")
    c.segment((X(90), 1.1), (X(90), 1.3), color=MARK, width=1.4)
    c.text((X(100) + 0.25, 1.0), r"\%", pos="right")
