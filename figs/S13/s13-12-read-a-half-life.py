"""S13, Chapter 12, fig:dec-read-a-half-life. The same half-life read from two starts on one curve."""

from _s13 import page
from _s13_12 import ALPHA, LIVE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = 8.0                                 # minutes, a made-up isotope


def y(t):
    return 80 * 0.5 ** (t / T)


STARTS = (0, 80, 40, LIVE), (12, y(12), y(20), ALPHA)
assert abs(y(8) - 40) < 1e-9 and abs(y(20) / y(12) - 0.5) < 1e-12


@figure("s13-12-read-a-half-life", size=(FULL, 2.7), kind="graph",
        alt="A falling curve of radiation against time in minutes. It starts at 80. Two readings are marked. From 80 at 0 minutes to "
            "40 at 8 minutes it takes 8 minutes. From 28 at 12 minutes to 14 at 20 minutes it takes 8 minutes too.")
def curve(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 30), (0, 88), box=(1.3, 1.3, 12.6, 5.9))
    f.axes("", r"\text{Radiation}", "", "", xticks=(0, 4, 8, 12, 16, 20, 24, 28), yticks=(0, 20, 40, 60, 80))
    c.curve(f.fn(y), color="ink")
    c.text((6.95, 0.45), "Time (min)")
    for t, a, b, colour in STARTS:
        c.segment(f(t, a), f(t, b), color=colour, width=1.2, dash="dashed")
        c.arrow(f(t, b), f(t + T, b), color=colour, width=1.4)
        c.point(f(t, a), color=colour)
        c.point(f(t + T, b), color=colour)
        c.text(f(t + T / 2, b) - (0, 0.3), "8 min", color=colour, size="footnotesize")
    c.text(f(1.0, 82), "start here", pos="right", size="footnotesize", color=LIVE)
    c.text(f(12.8, 33), "or here", pos="right", size="footnotesize", color=ALPHA)
