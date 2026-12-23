"""E1, Chapter 12, fig:pil-charged. The share of charged molecules of a weak acid with pKa 3.5 against the pH."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, BAND, tint, words

from chb.figlib import BACK, WIDE, figure
from chb.figlib import physics as ph

PKA = 3.5


def charged(x):
    """The charged share at the pH x."""
    return 1 / (1 + 10 ** (PKA - x))


assert [round(100 * charged(x), 1) for x in (1.5, 3.5, 4.5, 5.5, 6.5)] == [1.0, 50.0, 90.9, 99.0, 99.9]


@figure("e1-12-charged-or-not", size=(WIDE, 2.4), kind="graph",
        alt="A curve in the shape of an S against the pH from 0 to 8. It has 1 percent at pH 1.5, 50 percent at pH 3.5 and 99.9 percent at pH 6.5, each with a dot. A band near 1.7 is the "
            "stomach before a meal, and a band from 6 to 7.4 is the small intestine.")
def curve(c):
    page(c, WIDE, 2.4)
    w = WIDE * 2.54
    f = ph.Frame(c, (0, 8), (0, 100), box=(1.0, 1.05, w - 0.6, 4.75))
    for a, b, col, t in ((1.2, 2.2, ACTIVE, "stomach"), (6.0, 7.4, BAND, "small intestine")):
        c.path([f(a, 0), f(b, 0), f(b, 100), f(a, 100)], closed=True, color=None, fill=tint(col, 0.86), layer=BACK)
        words(c, f((a + b) / 2, 0)[0], 5.0, t)
    f.axes("", "", "", "", xticks=range(0, 9), yticks=(0, 50, 100), over=(0.2, 0.0))
    c.path(f.fn(lambda x: 100 * charged(x), 0, 8), color=ACTIVE, width=1.8)
    for x in (1.5, 3.5, 6.5):
        c.point(f(x, 100 * charged(x)), color=ACTIVE, r=2.6)
    c.text(f(1.55, 6), "1 percent", pos="above", halo=True, gap=4)
    c.text(f(3.5, 50), "half and half", pos="right", halo=True, gap=6)
    c.text(f(6.5, 99), "99.9 percent", pos="below", halo=True, gap=6)
    c.text((w - 0.4, 0.3), "pH of the water around", pos="left", gap=0)
    c.text((0.35, 5.6), "charged molecules (percent)", pos="right", gap=0)
    assert np.isclose(charged(PKA), 0.5)
