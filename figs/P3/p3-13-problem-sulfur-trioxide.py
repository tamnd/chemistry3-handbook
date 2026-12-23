"""P3, Chapter 13, fig:sqz-problem-sulfur-trioxide. The share of an unnamed gas that has reacted, at three pressures."""

import math

from _p3_13 import ATM, LEAF, PLUM, SKY, page, ph, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = ((600, 2.355e7), (700, 8.166e4), (800, 1186.0), (900, 44.67), (1000, 3.266), (1100, 0.3589))      # 2 SO2 + O2 = 2 SO3, JANAF tables 1998


def constant(T):
    for (a, x), (b, y) in zip(ROWS, ROWS[1:]):
        if T <= b:
            u = (1 / T - 1 / a) / (1 / b - 1 / a)
            return math.exp(math.log(x) + u * math.log(y / x))
    raise ValueError(T)


def reacted(T, p):
    """The share a of X from two X with one O2: a^2 (3 - a) / (1 - a)^3 = K p."""
    lo, hi, goal = 1e-9, 1 - 1e-12, constant(T) * p
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * m * (3 - m) / (1 - m) ** 3 < goal else (lo, m)
    return 100 * (lo + hi) / 2


TS = [400 + 3.5 * k for k in range(101)]


@figure("p3-13-problem-sulfur-trioxide", size=(FULL, 3.1), kind="graph",
        alt="A map without its equation. The share of the gas X that has reacted at balance falls from nearly 100 percent at "
            "400 degrees Celsius to between 20 and 60 percent at 750. The highest curve is for 10 atmospheres, the middle one "
            "for 1 and the lowest for 0.1.")
def problem_sulfur_trioxide(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (400, 750), (0, 100), box=(1.6, 1.05, 10.6, 6.7))
    f.axes("t", "\\text{X that has reacted}", "°C", "percent", xticks=(400, 450, 500, 550, 600, 650, 700, 750), yticks=(0, 20, 40, 60, 80, 100))
    for p, colour in ((10, PLUM), (1, LEAF), (0.1, SKY)):
        ys = [reacted(t + 273.15, p * ATM) for t in TS]
        f.curve((TS, ys), color=colour, width=1.9)
        words(c, f(750, ys[-1]), f"{p} atm", pos="right", color=colour, gap=5)
    c.path([(2.2, 1.55), (5.4, 1.55), (5.25, 1.85), (5.42, 2.05), (5.2, 2.35), (2.2, 2.35)], closed=True, fill="#FBF7EC", color="#8A7B52", width=0.8)
    words(c, (3.6, 1.95), "X + ...", color="#8A7B52")
