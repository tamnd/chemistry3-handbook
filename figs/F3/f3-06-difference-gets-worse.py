"""F3, Chapter 6, fig:prp-difference-gets-worse. The relative uncertainty of x - y for two inputs of 0.1 percent."""

from math import hypot

from _f3_06 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def worse(q):
    """In percent of the difference, when y = q x."""
    return 0.1 * hypot(1, q) / (1 - q)


assert f"{worse(0.5):.1f} {worse(0.9):.1f} {worse(0.99):.0f}" == "0.2 1.3 14"


@figure("f3-06-difference-gets-worse", size=(FULL * 0.9, 2.6), aspect="auto", kind="graph",
        alt="A curve of the uncertainty of a difference in percent, against the size of the second number in percent of the first. It starts at 0.1, is "
            "0.2 at 50 percent and 1.3 at 90 percent, and shoots up to 14 at 99 percent.")
def difference_gets_worse(c):
    f = ph.Frame(c, (0, 104), (0, 16))
    f.axes("", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(0, 5, 10, 15), over=(0, 0))
    c.text(f(52, -3.6), "$y$, in percent of $x$")
    c.text(f(0, 17.3), r"uncertainty of $x - y$, in percent of it", pos="right", gap=0)
    q = [0.99 * i / 400 for i in range(400)] + [0.99]
    c.path([f(100 * v, worse(v)) for v in q], color=MEAN, width=1.9)
    c.segment(f(0, 0.1), f(100, 0.1), color=READ, width=1.4)
    c.text(f(16, 1.5), r"$x$ and $y$: 0.1\%", color=READ, pos="right", gap=0)
    for v, words, dx, dy in ((0.5, r"0.2\%", -1, 2.6), (0.9, r"1.3\%", -3, 2.4), (0.99, r"14\%", -3, 0)):
        p = f(100 * v, worse(v))
        c.point(p, color=MEAN, r=3.0)
        c.text(f(100 * v + dx, worse(v) + dy), words, pos="left", gap=0, color=MEAN)
