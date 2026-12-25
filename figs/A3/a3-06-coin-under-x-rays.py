"""A3, Chapter 6, fig:flm-coin-fig. The first X-ray lines of nickel and copper from an alloy of 75 percent copper."""

from _a3 import ANALYTE, DISTURB, model, page, tint
from _a3_06 import bell, words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

H = 2.6
NICKEL, COPPER = (0.0102 * 27 ** 2, 0.0102 * 28 ** 2)      # keV, eq:flm-moseley
WIDTH = 0.16                                                # keV, invented
assert (round(1000 * NICKEL), round(1000 * COPPER)) == (7436, 7997)


@figure("a3-06-coin-under-x-rays", size=(WIDE, H), aspect="auto", kind="spectrum",
        alt="Counts against the energy from 7.0 to 8.5 kiloelectronvolts. A small peak stands at 7.44 for nickel and a peak three times as high at 8.00 for copper. They do not touch each other.")
def coin(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (7.0, 8.5), (0, 3.5), box=(1.0, 1.1, 10.3, 5.8))
    for at, high, ink, name in ((NICKEL, 1, DISTURB, "nickel"), (COPPER, 3, ANALYTE, "copper")):
        xs = [at - 0.4 + 0.004 * k for k in range(201)]
        c.polygon([f(xs[0], 0), *[f(x, bell(x, at, WIDTH, high)) for x in xs], f(xs[-1], 0)], fill=tint(ink, 0.7), color=ink, width=1.4)
        words(c, f(at, 0)[0], f(0, high)[1] + 0.3, f"{name}, {at:.2f} keV", color=ink)
    f.axes("", "", "", "", xticks=(7.0, 7.2, 7.4, 7.6, 7.8, 8.0, 8.2, 8.4), yticks=(), grid=False, over=(0.2, 0))
    words(c, 5.65, 0.3, "energy of the X-ray, keV", color="mutedtext")
    words(c, 0.2, 6.25, "counts", pos="right", color="mutedtext")
    model(c, 10.6, 6.25)
