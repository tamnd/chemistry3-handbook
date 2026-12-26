"""I2, Chapter 10, fig:stb-one-crossing. Free and held ammonia for 0.010 mol/L of nickel(II), one on top of the other, and the line of 0.10."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, Frame, free_from_totals, mean

from chb.figlib import FULL, figure, tint

H = 3.0
OPEN, HELD, LINE = "#0E7490", "#1D4ED8", "#B45309"


@figure("i2-10-one-crossing", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two layers over the free ammonia from 0 to 0.10 mol/L. The lower one, free, climbs as a straight line. The upper one, held, lies on it. "
            "The upper edge crosses the level line of 0.10 once, at 0.0646.")
def crossing(c):
    page(c, FULL, H)
    f = Frame(c, 1.7, 1.0, 12.9, 6.6, (0, 0.10), (0, 0.15))
    held = lambda x: 0.010 * mean(AMMONIA["Ni"], x)
    xs = [0.10 * (k / 150) ** 2 for k in range(151)]
    top = [f.at(x, x + held(x)) for x in xs]
    c.polygon([f.at(0, 0), f.at(0.10, 0), f.at(0.10, 0.10)], fill=tint(OPEN, 0.8), color=None, width=0)
    c.polygon([f.at(0, 0), *top, f.at(0.10, 0.10)], fill=tint(HELD, 0.8), color=None, width=0)
    f.axes([0, 0.02, 0.04, 0.06, 0.08, 0.10], [0, 0.05, 0.10, 0.15], xname="free ammonia in mol/L", yname="ammonia in mol/L",
           xl=["0", "0.02", "0.04", "0.06", "0.08", "0.10"], yl=["0", "0.05", "0.10", "0.15"], grid=False)
    c.path(top, color=HELD, width=2.0)
    c.segment(f.at(0, 0), f.at(0.10, 0.10), color=OPEN, width=1.6)
    c.segment(f.at(0, 0.10), f.at(0.10, 0.10), color=LINE, width=1.6, dash="dashed")
    x = free_from_totals(AMMONIA["Ni"], 0.010, 0.10)
    assert round(x, 4) == 0.0646 and all(q[1] > p[1] for p, q in zip(top, top[1:]))
    c.segment(f.at(x, 0.10), f.at(x, 0), color=LINE, width=1.2, dash="dashed")
    c.circle(f.at(x, 0.10), 0.11, fill=LINE, color="white", width=0.8)
    c.text(f.at(0.080, 0.034), STRUT + "free", gap=0, color=OPEN)
    c.text(f.at(0.040, 0.054), STRUT + "held", gap=0, color=HELD)
    c.text(f.at(0.002, 0.108), STRUT + "put in: 0.10", pos="right", gap=0, color=LINE)
    c.label((f.x(x) + 0.12, f.low + 0.3), "0.0646", pos="right", gap=0, color=LINE)
