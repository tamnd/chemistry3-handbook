"""P2, Chapter 8, fig:pro-kw-with-temperature. The pH of neutral water falls when the water gets warm."""

from _p2_08 import ACID, BASE, PKW

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

NEUTRAL = {t: p / 2 for t, p in PKW.items()}
assert round(NEUTRAL[100], 2) in (6.12, 6.13) and round(NEUTRAL[50], 2) == 6.63


def through(t):
    """The curve of the fourth degree through the five points of the table."""
    s = 0.0
    for a, y in NEUTRAL.items():
        w = y
        for b in NEUTRAL:
            if b != a:
                w *= (t - b) / (a - b)
        s += w
    return s


@figure("p2-08-kw-with-temperature", size=(0.8 * FULL, 2.5), kind="graph", aspect="auto",
        alt="The pH of neutral water against temperature. It falls in a gentle curve from 7.5 at 0 degrees over 7.0 at 25 "
            "degrees and 6.6 at 50 degrees to 6.1 at 100 degrees. Above the curve a solution is basic, below it "
            "acidic.")
def kw_with_temperature(c):
    pl.plot_frame(c, 0, 100, 5.5, 8, x="t", xunit="°C", y="\\mathrm{pH}", xticks=range(0, 101, 25),
                  yticks=(5.5, 6, 6.5, 7, 7.5, 8))
    c.segment((0, 7), (100, 7), color="muted", width=0.7, dash="dashed")
    c.curve([(t, through(t)) for t in range(0, 101, 2)], color="accent", width=1.5)
    for t, y in NEUTRAL.items():
        c.point((t, y), color="accent", r=2.8)
    c.text((72, 7.42), "basic: more OH$^-$", pos="center", color=BASE)
    c.text((30, 6.1), "acidic: more H$_3$O$^+$", pos="center", color=ACID)
