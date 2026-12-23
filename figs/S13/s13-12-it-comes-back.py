"""S13, Chapter 12, fig:dec-it-comes-back. The radiation of clean actinium grows twice, and the liquid that is left over fades."""

from _s13 import page
from _s13_12 import ALPHA, HALF, LIVE, MIN, left

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = HALF["Fr-223"] / MIN
AGAIN = 150                             # minutes: the sample is cleaned a second time


def grow(t):
    return 1 - left(t, T)


assert grow(120) > 0.97 and abs(left(2 * T, T) - 0.25) < 1e-12


@figure("s13-12-it-comes-back", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of radiation against time. On the left, clean actinium: the curve starts at zero, grows fast, and is "
            "nearly level after two hours. Then the sample is cleaned again, the curve falls to zero, and it grows along the same "
            "curve once more. On the right, the liquid that was left over: the curve starts at 1 and falls, to one half after 22 "
            "minutes and to one quarter after 44 minutes.")
def two(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 5), (0, 1.1), box=(1.0, 1.3, 7.2, 5.4))
    f.axes("", r"\text{Radiation}", "", "", xticks=range(6), yticks=(0, 0.5, 1))
    c.curve(f.fn(lambda t: grow(60 * t), 0, AGAIN / 60), color=LIVE)
    c.segment(f(AGAIN / 60, grow(AGAIN)), f(AGAIN / 60, 0), color=LIVE, width=0.8, dash="dashed")
    c.curve(f.fn(lambda t: grow(60 * t - AGAIN), AGAIN / 60, 5), color=LIVE)
    c.text((4.1, 0.45), "Time (h)")
    c.text((10.7, 0.45), "Time (h)")
    c.text((4.15, 6.2), "the clean actinium")
    c.text(f(1.35, 0.42), "clean", size="footnotesize")
    c.arrow(f(0.82, 0.38), f(0.08, 0.06), color="ink", width=0.8)
    c.text(f(3.95, 0.42), "clean again", size="footnotesize")
    c.arrow(f(3.0, 0.38), f(2.6, 0.06), color="ink", width=0.8)
    g = ph.Frame(c, (0, 2.2), (0, 1.1), box=(8.75, 1.3, 12.7, 5.4))
    g.axes("", "", "", "", xticks=(0, 1, 2), yticks=(0, 0.5, 1))
    c.curve(g.fn(lambda t: left(60 * t, T), 0, 2.2), color=ALPHA)
    for k in (1, 2):
        c.helper(g(k * T / 60, 0), g(k * T / 60, 0.5 ** k))
        c.helper(g(0, 0.5 ** k), g(k * T / 60, 0.5 ** k))
        c.point(g(k * T / 60, 0.5 ** k), color=ALPHA)
    c.text((10.75, 6.2), "the liquid left over")
    c.text(g(0.45, 0.56), "one half", pos="right", size="footnotesize")
    c.text(g(0.8, 0.31), "one quarter", pos="right", size="footnotesize")
