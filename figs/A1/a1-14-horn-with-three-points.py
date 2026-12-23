"""A1, Chapter 14, fig:qua-horn. The horn of Horwitz with a tablet, a juice and a serum on it, and what the nine laboratories did."""

import math

from _a1_14 import ANALYTE, GREY, TITRANT, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def rsd(w):
    """The scatter between laboratories in percent for the mass fraction w."""
    return 2 * w ** (-0.1505)


SERUM = 57.2e-6 * 176.12 / 1000
assert (round(rsd(0.5), 1), round(rsd(5e-4), 1), round(rsd(SERUM))) == (2.2, 6.3, 11)


@figure("a1-14-horn-with-three-points", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A shape like a horn that opens to the right. Across are mass fractions from 1 to a billionth, up and down the scatter between laboratories. At one it is 2 percent to each side, at a millionth 16 percent, at a billionth "
            "45. Marked: a vitamin tablet at 2, a juice at 6 and a serum at 11 percent. A dot at 10.8 percent is the scatter of the nine laboratories.")
def horn(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 9), (-50, 50), box=(1.5, 1.35, 12.4, 5.95))
    xs = [9 * k / 120 for k in range(121)]
    up = f.pts(xs, [rsd(10 ** -x) for x in xs])
    low = f.pts(xs, [-rsd(10 ** -x) for x in xs])
    c.polygon([tuple(p) for p in up] + [tuple(p) for p in reversed(low)], fill=tint(GREY, 0.88), color=None)
    f.axes("", "", "", "", xticks=(0, 3, 6, 9), xticklabels=("1", r"\text{1 in 1000}", r"\text{1 in a million}", r"\text{1 in a billion}"), yticks=(-40, -20, 0, 20, 40),
           yticklabels=("$-40$", "$-20$", "0", "$+20$", "$+40$"), grid=False, over=0.05)
    c.segment(f(0, 0), f(9, 0), color="ink", width=0.8)
    c.curve(up, color=GREY, width=2.0)
    c.curve(low, color=GREY, width=2.0)
    for w, name, dy in ((0.5, "a vitamin tablet", 1.2), (5e-4, "a juice", 1.2), (SERUM, "a serum", 1.2)):
        x, r = -math.log10(w), rsd(w)
        c.segment(f(x, -r), f(x, r), color=TITRANT, width=2.2)
        c.segment(tuple(f(x, r) + (0, 0.08)), tuple(f(x, r) + (0, dy - 0.45)), color="muted", width=0.6)
        words(c, tuple(f(x, r) + (-0.2 if w == 0.5 else 0, dy)), name, pos="right" if w == 0.5 else "center")
        words(c, tuple(f(x, r) + (-0.2 if w == 0.5 else 0, dy - 0.4 + 0.12)), "", colour=TITRANT)
        words(c, tuple(f(x, -r) + (0.35 if w == 0.5 else 0, -0.35)), f"{r:.0f} percent", colour=TITRANT)
    c.circle(f(-math.log10(SERUM), 10.8), 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
    words(c, tuple(f(-math.log10(SERUM), 10.8) + (0.3, -0.3)), "the nine: 10.8", pos="right", colour=ANALYTE)
    words(c, (1.5, 6.25), "scatter between laboratories, percent", pos="right", colour="mutedtext")
    words(c, (13.1, 0.4), "how much of it is there, by mass", pos="left", colour="mutedtext")
