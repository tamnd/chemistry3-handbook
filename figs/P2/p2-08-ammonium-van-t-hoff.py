"""P2, Chapter 8, fig:pro-ammonium-van-t-hoff. The line that gives the enthalpy of the proton step, and what is left."""

from _p2_08 import ACID
from _p2_08_bates import CUT, DEG, KELVIN, LN10, PKA, REST, SLOPE, UPKA

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

X, LEFT = 1000 / KELVIN, -1000 * REST / LN10           # the residuals as thousandths of pKa
assert 1.9 < max(abs(LEFT)) < 2.1 and sum(LEFT > 0) == 6


@figure("p2-08-ammonium-van-t-hoff", size=(WIDE, 3.6), kind="graph", aspect="auto",
        alt="Two graphs against 1000 divided by the temperature in kelvin. Above, the logarithm of the acid constant of the "
            "ammonium ion: eleven points from 50 degrees Celsius at the left to 0 degrees at the right, on a falling "
            "straight line. Below, the distance of each point from the line in thousandths of pKa, with error bars. All "
            "of them lie between minus 2 and plus 2.")
def ammonium_van_t_hoff(c):
    xr, xt = (3.05, 3.7), (3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7)
    f = pl.Frame(c, xr, (-23.6, -19), box=(0, 6.6, 20.0, 17.6))
    f.axes("", "\\ln K_\\mathrm{a}", xticks=xt, xticklabels=[""] * 7, yticks=range(-23, -18), over=(0.8, 0.7))
    c.segment(*(f(x, CUT + SLOPE * x / 1000) for x in (3.07, 3.69)), color="ink", width=1.0)
    c.points(f.pts(X, -LN10 * PKA), color=ACID, r=2.6)
    for i in (0, 5, 10):
        c.label(f(X[i], -LN10 * PKA[i]), f"{DEG[i]:.0f}\\,^\\circ\\mathrm{{C}}", pos="above right", color=ACID, gap=4)
    c.label(f(3.12, -22.4), "\\Delta_\\mathrm{r}H = 52.25 \\pm 0.04\\ \\mathrm{kJ/mol}", pos="right")
    g = pl.Frame(c, xr, (-4, 4), box=(0, 0, 20.0, 4.2))
    g.axes("1000/T", "", "K^{-1}", xticks=xt, yticks=(-3, 0, 3), over=(0.8, 0.5))
    c.segment(g(3.05, 0), g(3.7, 0), color="ink", width=0.8)
    g.errorbars(X, LEFT, yerr=1000 * UPKA, color=ACID, r=2.0)
    c.text(g(3.05, 4) + (0.1, 0.6), "distance from the line, in thousandths of p$K_\\mathrm{a}$", pos="right", gap=4)
