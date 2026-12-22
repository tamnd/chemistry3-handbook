"""F1, Chapter 5, fig:are-substitution. One curve above two scales: the time in seconds, and in units of 600 s."""

from _f1_05 import AREA, CURVE, I0, TAU, charge, current

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-substitution", size=(WIDE, 3.0), kind="graph",
        alt="A current that falls from 0.50 ampere, with two scales below it. The upper scale has the time from 0 to 1800 seconds, "
            "the lower one the same time in units of 600 seconds, from 0 to 3. One strip is marked. It goes from 480 to 600 "
            "seconds, and on the lower scale from 0.8 to 1.0.")
def substitution(c):
    f = ph.Frame(c, (0, 1800), (0, 0.55), box=(0, 0, 11.6, 5.2))
    a, b = 480, 600
    assert (a / TAU, b / TAU) == (0.8, 1.0) and abs((charge(b) - charge(a)) / I0 / TAU - 0.0814) < 1e-4
    c.polygon([f(a, 0), *(f(a + 6 * i, current(a + 6 * i)) for i in range(21)), f(b, 0)], fill=tint(AREA, 0.5), color=AREA, width=0.9)
    f.axes("", "", "", "", xticks=(0, 300, 600, 900, 1200, 1500, 1800), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), over=0.3)
    c.curve([f(10 * i, current(10 * i)) for i in range(181)], color=CURVE, width=1.7)
    c.text((11.5, 4.45), "current (A)", pos="left", color=CURVE, gap=0)
    c.text(f(395, 0.05), "120 s", pos="center", color=AREA)
    c.text((11.6, -0.95), "time in seconds", pos="left", gap=0)
    y = -1.75
    c.segment((0, y), (11.9, y), width=0.9)
    for i in range(7):
        x = f(300 * i, 0)[0]
        c.segment((x, y), (x, y - 0.12), width=0.7)
        c.text((x, y - 0.2), f"{i / 2:g}", pos="below", gap=0)
    c.polygon([(f(a, 0)[0], y), (f(b, 0)[0], y), (f(b, 0)[0], y + 0.22), (f(a, 0)[0], y + 0.22)], fill=tint(AREA, 0.5), color=AREA, width=0.9)
    c.text((f(395, 0)[0], y + 0.33), "0.2", pos="center", color=AREA)
    c.text((11.6, y - 1.0), "time in units of 600 s", pos="left", gap=0)
