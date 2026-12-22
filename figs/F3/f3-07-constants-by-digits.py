"""F3, Chapter 7, fig:rep-constants-by-digits. Seven constants of CODATA 2022 by their relative standard uncertainty."""

import math

from _f3_07 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# name, uncertainty and value in units of the last digit of the uncertainty, from the list allascii.txt of NIST (codata2022)
LIST = [("constant of gravitation", 15, 667430), ("molar volume of silicon", 60, 1205883199), ("lattice spacing of silicon", 32, 1920155716),
        ("atomic mass constant", 52, 166053906892), ("Bohr radius", 82, 529177210544), ("Rydberg constant", 12, 10973731568157),
        ("g-factor of the electron", 36, 200231930436092)]
X = [-math.log10(u / v) for _, u, v in LIST]
assert [round(x, 2) for x in X] == [4.65, 7.30, 7.78, 9.50, 9.81, 11.96, 12.75]


@figure("f3-07-constants-by-digits", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A logarithmic axis from ten to the minus 4 to ten to the minus 13. The constant of gravitation stands at 2 times ten to the "
            "minus 5, the molar volume and the lattice spacing of silicon near ten to the minus 8, the atomic mass constant and the Bohr "
            "radius at a few times ten to the minus 10, the Rydberg constant at ten to the minus 12 and the g-factor of the electron at 2 "
            "times ten to the minus 13.")
def constants_by_digits(c):
    f = ph.Frame(c, (4, 13.4), (0, 8))
    y0 = f.yr[0]
    c.path([f(4, y0), f(13.4, y0)], color="ink", width=0.7)
    for k in range(4, 14):
        c.tick(f(k, y0), (0, 1))
        c.label(f(k, y0), rf"10^{{-{k}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for i, ((name, _, _), x) in enumerate(zip(LIST, X)):
        y = 0.95 + 1.08 * i
        colour = MEAN if i == 0 else READ
        c.segment(tuple(f(x, y0)), tuple(f(x, y)), color=colour, width=0.6)
        c.point(f(x, y), color=colour, r=2.6)
        c.text(f(x, y), name, pos="right" if i == 0 else "left", gap=6, color=colour)
    c.text(f(13.4, -1.75), "relative standard uncertainty", pos="left", gap=0)
