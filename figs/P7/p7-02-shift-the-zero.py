"""P7, Chapter 2, fig:sit-shift-the-zero. Three zeros, three sets of numbers, one distance."""

from _p7 import STRUT, page
from _p7_02 import POTENTIAL, volts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMES = (("Zn", "zinc"), ("Cu", "copper"), ("Ag", "silver"))
assert round(POTENTIAL["Ag"] - POTENTIAL["Zn"], 2) == 1.56


@figure("p7-02-shift-the-zero", size=(FULL, 2.9), kind="graph",
        alt="Three upright rulers with the marks of zinc, copper and silver at the same heights. With the zero at hydrogen the numbers "
            "are -0.762, +0.339 and +0.799. With the zero at silver chloride they are -0.984, +0.117 and +0.577. With the zero at "
            "copper they are -1.101, 0 and +0.460. The distance from zinc to silver is 1.56 volts each time.")
def shift(c):
    page(c, FULL, 2.9)

    def y(v):
        return 1.2 + 2.75 * (v + 0.9)

    for n, (words, zero) in enumerate((("hydrogen", 0.0), ("silver chloride", POTENTIAL["AgCl"]), ("copper", POTENTIAL["Cu"]))):
        x = 2.75 + 4.0 * n
        c.segment((x, y(-0.9)), (x, y(1.0)), width=1.2)
        for name, word in NAMES:
            v = POTENTIAL[name]
            c.segment((x - 0.16, y(v)), (x + 0.16, y(v)), color="accent", width=1.8)
            c.label((x + 0.22, y(v)), volts(v - zero), pos="right", color="accent", gap=1)
            if n == 0:
                c.text((x - 0.3, y(v)), STRUT + word, pos="left", gap=2)
        c.path([(x - 0.06, y(zero)), (x - 0.42, y(zero) + 0.15), (x - 0.42, y(zero) - 0.15)], closed=True, width=0.6, fill="ink")
        if n < 2:
            c.text((x - 0.5, y(zero)), r"\textbf{0}", pos="left", gap=1)
        c.text((x, 0.95), STRUT + "zero at", pos="below", gap=0)
        c.text((x, 0.5), STRUT + words, pos="below", gap=0)
        if n:
            c.helper((x - 0.16, y(POTENTIAL["Ag"])), (x - 1.1, y(POTENTIAL["Ag"])))
            c.helper((x - 0.16, y(POTENTIAL["Zn"])), (x - 1.1, y(POTENTIAL["Zn"])))
            ph.dimension(c, (x - 1.0, y(POTENTIAL["Zn"])), (x - 1.0, y(POTENTIAL["Ag"])), None, offset=0.0, ext=False)
            c.text((x - 1.05, y(-0.35)), "1.56 V", pos="left", gap=1)
