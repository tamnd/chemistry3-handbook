"""P7, Chapter 10, fig:duk-ducks-of-six-speeds. The same couple at six scan speeds."""

from _p7 import STRUT, page
from _p7_10 import SPEEDS, draw, duck, names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-ducks-of-six-speeds", size=(FULL, 3.5), kind="graph",
        alt="Six ducks inside each other, the current density in milliamperes for each square centimetre against the potential past the middle. Their first peaks are 0.16, 0.22, 0.32, 0.45, 0.64 and 0.90 high, for 0.05 to 1.6 volts "
            "in a second. All first peaks stand on one dashed line at 28.5 millivolts and all second peaks on another at minus 30.")
def six(c):
    page(c, FULL, 3.5)
    f = ph.Frame(c, (-200, 200), (-0.7, 1), box=(1.5, 1.25, 12.6, 7.8))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(-0.5, 0, 0.5, 1), over=0.12)
    names(c, f, "potential past the middle, mV", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    c.segment(f(28.5, 0), f(28.5, 0.97), color="muted", width=0.9, dash="dashed")
    c.segment(f(-29.6, 0), f(-29.6, -0.68), color="muted", width=0.9, dash="dashed")
    for v in SPEEDS:
        curve, n = duck(v)
        draw(c, f, curve, n, width=1.7, heads=(0, 0) if v < 1.6 else (0.42, 0.42))
        x, y = max(curve, key=lambda p: p[1])
        spot(c, f, x, y, r=0.06)
    c.text(f(28.5, 0.9), STRUT + "1.6 V/s", pos=45, gap=4)
    c.text(f(-190, 0.86), STRUT + "from the inside out:", pos="right", gap=0)
    c.text(f(-190, 0.75), STRUT + "0.05, 0.1, 0.2, 0.4,", pos="right", gap=0)
    c.text(f(-190, 0.64), STRUT + "0.8 and 1.6 V/s", pos="right", gap=0)
