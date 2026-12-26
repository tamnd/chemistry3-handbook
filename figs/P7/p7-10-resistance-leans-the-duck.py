"""P7, Chapter 10, fig:duk-resistance-leans-the-duck. A fast couple without and with a resistance in the liquid."""

from _p7 import STRUT, page
from _p7_10 import RT_F, draw, names, peaks, scan, spot, volts, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

UNIT, OHM = 0.10 / 0.4463, 300                      # mA for a peak of 0.10 mA, and ohm


def curve(ohm):
    o, n = scan(-10.0, 10.0, rho=ohm * UNIT / 1000 / RT_F)
    return [(volts(x), UNIT * y) for x, y in o], n, [(volts(x), UNIT * y) for x, y in peaks((o, n))]


@figure("p7-10-resistance-leans-the-duck", size=(FULL, 3.3), kind="graph",
        alt="Two ducks in one graph, the current in milliamperes against the potential that the instrument shows. Dashed, without a resistance: peaks at 28 and minus 30 millivolts. Solid, with 300 ohm: lower and broader, with the "
            "first peak at about 60 and the second at about minus 60 millivolts. Two short arrows show the shifts outwards.")
def leans(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (-250, 250), (-0.09, 0.12), box=(1.5, 1.25, 12.6, 7.25))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(-0.05, 0, 0.05, 0.1), over=0.12)
    names(c, f, "potential past the middle, as the instrument shows it, mV", "current, mA", down=0.85, up=0.2)
    zero(c, f)
    plain, n, a = curve(0)
    leaning, n, b = curve(OHM)
    assert round(b[0][0] - b[1][0]) == 123
    draw(c, f, plain, n, colour="ink", width=1.6, dash="dashed", heads=(0, 0))
    draw(c, f, leaning, n, width=2.3)
    for p, q, y in ((a[0], b[0], 0.112), (a[1], b[1], -0.082)):
        spot(c, f, *p, r=0.07)
        spot(c, f, *q, r=0.07)
        c.arrow(f(p[0], y), f(q[0], y), color="ink", width=1.3)
    c.text(f(-12, 0.075), STRUT + "no resistance", pos="left", gap=4)
    c.text(f(110, 0.083), STRUT + "300 ohm", pos=45, gap=3, color="accent")
