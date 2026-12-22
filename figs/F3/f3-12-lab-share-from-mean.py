"""F3, Chapter 12, fig:awt-lab-share-from-mean. The heavy coins in a bag of ten against the mean mass of a coin, with three simulated bags."""

from _f3_12 import HEAVY, MEAN
from _f3_12_lab import DISPLAY, M_HEAVY, M_LIGHT, U_ROUND, found

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f3-12-lab-share-from-mean", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="A straight line from 2.3 grams and no heavy coin to 3.9 grams and ten heavy coins. Three bags lie on it, at 2.5, 2.9 and 3.4 grams, "
            "near 1, 4 and 7 heavy coins.")
def lab_share_from_mean(c):
    f = ph.Frame(c, (2.2, 4.0), (0, 10.5))
    f.axes("", "", xticks=(2.4, 2.8, 3.2, 3.6, 4.0), yticks=(0, 2, 4, 6, 8, 10), over=(0, 0))
    c.text(f(2.2, 11.3), "heavy coins among 10", pos="right", gap=0)
    c.text(f(4.0, -1.8), "mean mass of a coin in g", pos="left", gap=0)
    c.path([f(M_LIGHT, 0), f(M_HEAVY, 10)], color=MEAN, width=1.1)
    for b, d in DISPLAY.items():
        n, u = found(d)
        c.path([f(d / 10, 0), f(d / 10, n), f(2.2, n)], color="muted", width=0.6, dash="dashed")
        c.segment(f(d / 10, n - u), f(d / 10, n + u), color=HEAVY, width=1.6)
        c.point(f(d / 10, n), color=HEAVY, r=2.6)
        c.text(f(d / 10 + 0.04, n - 0.45), f"bag {b}", pos="right", gap=0, color=HEAVY)
    assert U_ROUND < 0.3
