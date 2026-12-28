"""T6, Chapter 2, fig:rfd-choose-the-order. The start of the interactive figure: order 1.5 through all fourteen readings, the leftovers, and the tank for 90 percent."""

from _t6 import GREY, REAL, curve, mol, page, plot, ring, says, words
from _t6_02 import ALL, band, fit, law, readings, tank90
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-choose-the-order", size=(FULL, 3.6), kind="graph",
        alt="A curve of order 1.5 through fourteen rings from 0 to 200 minutes. Below it a strip with what is left over, which goes "
            "below and above the grey band. On the right a tank with the space time that this law asks for, 1740 minutes.")
def views(c):
    page(c, FULL, 3.6)
    n = 1.5
    k, s = fit(n, ALL)
    at = plot(c, (1.4, 4.2, 9.6, 8.0), (0, 210), (0, 1), (), (0, 0.5, 1), "", "concentration, mol/L", ytick=lambda v: f"{v:g}")
    curve(c, at, law(n, k), 0, 210, colour=REAL)
    readings(c, at, ALL)
    at = plot(c, (1.4, 1.5, 9.6, 3.6), (0, 210), (-0.13, 0.13), (0, 50, 100, 150, 200), (-0.1, 0, 0.1), "time, min", "", ytick=lambda v: f"{v:.1f}".replace("-", "−") if v else "0")
    band(c, at, 0, 210, lambda t: -0.01, lambda t: 0.01)
    c.segment(at(0, 0), at(210, 0), color=GREY, width=0.8)
    for t, v in ALL:
        c.segment(at(t, 0), at(t, v - law(n, k)(t)), color=REAL, width=1.1)
        ring(c, *at(t, v - law(n, k)(t)))
    words(c, 9.5, 3.4, "left over", pos="left", colour="mutedtext")
    words(c, 11.8, 8.0, "order 1.5")
    tank(c, 11.8, 4.6, w=1.7, h=1.7, reach=0.45)
    assert 1000 < tank90(n, k) < 2500
    words(c, 11.8, 3.7, ["for 90 percent:", f"{round(tank90(n, k), -1):.0f} minutes"])
    words(c, 11.8, 2.4, ["mean miss", f"{s:.3f} mol/L"])
    says(c, 13.2, 0.35, "invented readings")
