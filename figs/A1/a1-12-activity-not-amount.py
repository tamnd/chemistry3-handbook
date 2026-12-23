"""A1, Chapter 12, fig:elc-activity. A calcium electrode in one amount of calcium, in water and in salt water."""

from _a1_12 import ANALYTE, RIGHT, S, STRUT, TITRANT, W, davies, dot, math, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HALF = S / 2
IN_WATER, IN_SALT = round(davies(2, 0.003), 3), round(davies(2, 0.103), 3)
assert (IN_WATER, IN_SALT) == (0.787, 0.370) and f"{HALF * math.log10(IN_WATER / IN_SALT):.1f}" == "9.7"
E = lambda a: HALF * math.log10(a)


@figure("a1-12-activity-not-amount", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A rising line of the voltage against the activity of calcium on an axis with powers of ten. In water the dot is at 0.00079, in salt water at 0.00037, and the two voltages differ by 9.7 mV. "
            "A dashed upright line at 0.00100 is the concentration of both glasses.")
def activity(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-3.8, -2.7), (-114, -78), box=(1.7, 1.1, W - 0.6, 5.7))
    ticks = (0.0002, 0.0003, 0.0005, 0.0007, 0.001, 0.0015)
    f.axes("", "", xticks=[math.log10(v) for v in ticks], xticklabels=("0.0002", "0.0003", "0.0005", "0.0007", "0.0010", "0.0015"), yticks=(-110, -100, -90, -80))
    c.text((W - 0.6, 0.3), STRUT + "activity of calcium", pos="left", gap=0)
    c.text((1.7, 6.15), "mV", pos="right", gap=0)
    c.path(f.fn(lambda x: HALF * x, -3.8, -2.7), color=RIGHT, width=1.8)
    c.path([f(-3, -114), f(-3, -78)], color="ink", width=1.0, dash="dashed")
    c.text(f(-3, -80) + (0.12, 0.1), STRUT + "the amount, in both", pos="right", gap=0)
    for g, ink, words in ((IN_WATER, ANALYTE, "in water"), (IN_SALT, TITRANT, "in salt water")):
        x = math.log10(g / 1000)
        c.path([f(-3.8, HALF * x), f(x, HALF * x)], color=ink, width=1.1, dash="dashed")
        dot(c, *f(x, HALF * x), ink, 0.12)
        c.text(f(x, HALF * x), STRUT + words, pos="above left" if ink == ANALYTE else "below right", gap=5, color=ink)
    a, b = E(IN_WATER / 1000), E(IN_SALT / 1000)
    c.arrow(f(-3.72, a), f(-3.72, b), color="ink", width=1.1, both=True)
    c.text(f(-3.7, (a + b) / 2), STRUT + "9.7 mV", pos="right", gap=3)
