"""S13, Chapter 12, fig:dec-problem-judge-the-curves. Three curves: a decay, a straight line, and a decay that ends on a level."""

from _s13 import page
from _s13_12 import LIVE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVES = (("A", lambda t: 80 * 0.5 ** (t / 10)), ("B", lambda t: 80 - 2 * t), ("C", lambda t: 20 + 60 * 0.5 ** (t / 8)))
assert CURVES[1][1](20) == 40 and CURVES[1][1](30) == 20 and CURVES[2][1](8) == 50


@figure("s13-12-problem-judge-the-curves", size=(FULL, 2.3), kind="graph",
        alt="Three small graphs of radiation against time from 0 to 40 minutes, each with a start at 80. A goes through 40 at 10 "
            "minutes, 20 at 20 and 10 at 30. B is a straight line that ends at zero after 40 minutes. C falls quickly and then "
            "stays a little above 20.")
def three(c):
    page(c, FULL, 2.3)
    for k, (name, y) in enumerate(CURVES):
        x = 0.8 + 4.4 * k
        f = ph.Frame(c, (0, 42), (0, 88), box=(x, 1.3, x + 3.5, 4.6))
        f.axes("", r"\text{Radiation}", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 20, 40, 60, 80))
        c.path([f(t / 2, y(t / 2)) for t in range(81)], color=LIVE, width=1.8)
        c.text(f(30, 74), name, size="large")
        c.text((x + 1.75, 0.45), "Time (min)", size="footnotesize")
