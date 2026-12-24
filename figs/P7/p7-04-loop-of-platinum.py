"""P7, Chapter 4, fig:lay-loop-of-platinum. The whole loop in 0.1 mmol/L of acid, from data/P7/platinum-dip."""

from _p7 import STRUT, page
from _p7_04 import curve, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = curve("sodium", "0")
LOW = min((up - down, e) for e, up, down in DATA if 0.45 < e < 0.62)[1]
assert abs(LOW - 0.53) < 0.02 and max(u for _, u, _ in DATA) > 600


@figure("p7-04-loop-of-platinum", size=(FULL, 3.1), kind="graph",
        alt="The current in microamperes against the potential from 0.12 to 0.84 volts. Up to 0.4 volts, a hill of 0.6 above and a valley of -0.55 below. Between 0.45 and "
            "0.6 volts both lines lie near zero. From 0.6 volts on, again a hill above and a valley below.")
def loop(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0.1, 0.85), (-0.65, 0.65), box=(1.5, 1.2, 12.6, 6.4))
    c.path([f(0.44, -0.65), f(0.61, -0.65), f(0.61, 0.65), f(0.44, 0.65)], closed=True, color=None, fill="#ECEFF3")
    f.axes("", "", "", "", xticks=(0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8), yticks=(-0.6, -0.3, 0, 0.3, 0.6), over=0.15)
    names(c, f, "volts against hydrogen in the same acid", "current, µA")
    c.segment(f(0.1, 0), f(0.85, 0), width=0.8)
    es = [e for e, _, _ in DATA]
    f.curve((es, [u / 1000 for _, u, _ in DATA]), width=1.6)
    f.curve((es, [d / 1000 for _, _, d in DATA]), width=1.6)
    c.text(f(0.525, 0.55), STRUT + "only the")
    c.text(f(0.525, 0.55) - (0, 0.42), STRUT + "layer")
    c.text(f(0.37, 0.52), STRUT + "hydrogen", color="mutedtext")
    c.text(f(0.665, 0.52), STRUT + "OH groups", color="mutedtext")
    c.text(f(0.665, 0.12), STRUT + "up", color="accent", pos="right", gap=0)
    c.text(f(0.665, -0.12), STRUT + "down", color="accent", pos="right", gap=0)
