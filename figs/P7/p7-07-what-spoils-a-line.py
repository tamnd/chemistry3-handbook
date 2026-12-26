"""P7, Chapter 7, fig:btv-what-spoils-a-line. The way back bends the left end, a resistance bends the right end."""

import math

from _p7 import STRUT, WATER, page, tint
from _p7_07 import BACK, TAFEL, minor, names, push_for

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

J0, OHM = 1.0, 5.0                                                     # microampere for each cm^2, ohm cm^2


def read(x, ohm=OHM):
    """The size of the overpotential in mV that a meter shows at lg |j| = x, with j in microampere for each cm^2."""
    j = 10**x
    return 1000 * push_for(j / J0) + ohm * j / 1000


LAST = read(4) - read(3)
assert round(LAST) == 163 and round(read(4) - read(4, 0)) == 50


@figure("p7-07-what-spoils-a-line", size=(FULL, 3.0), kind="graph",
        alt="The size of the overpotential against the current density on an axis with powers of ten from 0.1 to 100 thousand microamperes for each square "
            "centimetre. The curve is flat at the left end, straight in a tinted middle, and bends up at the right end. A dashed straight "
            "line goes through the middle part. In the step from 1000 to 10 thousand the curve rises by 163 millivolts, the line by 118.")
def spoils(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-1, 4.6), (0, 800), box=(1.5, 1.3, 12.6, 6.4))
    a, b = 0.65, 2.9
    c.path([f(a, 0), f(b, 0), f(b, 800), f(a, 800)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    minor(c, f, -1, 4)
    f.axes("", "", "", "", xticks=(-1, 0, 1, 2, 3, 4), xticklabels=("0.1", "1", "10", "100", "1000", "10{,}000"),
           yticks=(0, 200, 400, 600, 800), over=0.15)
    names(c, f, r"size of the current density $|j|$, µA/cm²", r"$|\eta|$ and the voltage in the liquid, mV", down=0.85, up=0.2)
    xs = [-1 + 5.6 * k / 300 for k in range(301)]
    f.curve((xs, [read(x) for x in xs]), color="accent", width=2.0)
    c.segment(f(0, 0), f(4.6, 4.6 * TAFEL), dash="dashed", width=1.0)
    c.text(f((a + b) / 2, 640), STRUT + "the part", pos="center")
    c.text(f((a + b) / 2, 565), STRUT + "that you may use", pos="center")
    c.text(f(-0.93, 200), STRUT + "the way back", pos="right", gap=0)
    c.arrow(f(-0.4, 165), f(-0.25, 45), width=0.8)
    c.text(f(4.15, 745), STRUT + "the resistance", pos="left", gap=0)
    c.path([f(3, read(3)), f(4, read(3)), f(4, read(4))], width=1.0)
    c.text(f(4, read(3) + 60), STRUT + "163 mV", pos="right", gap=2)
    assert read(4.6) < 800
