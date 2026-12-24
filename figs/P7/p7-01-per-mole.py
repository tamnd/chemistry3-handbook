"""P7, Chapter 1, fig:mob-per-mole. The whole and the share of one mole for hydrochloric acid."""

from _p7 import measured, page
from _p7_01 import acid, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = acid()
KAPPA = [(m, m * 1000 * v * 1e-4) for m, v in DATA]
BEST = max(KAPPA, key=lambda p: p[1])
assert BEST[0] == 5.5 and round(BEST[1], 1) == 84.1
assert 0.32 < DATA[[m for m, _ in DATA].index(6.0)][1] / 426.0 < 0.34


@figure("p7-01-per-mole", size=(FULL, 2.7), kind="graph",
        alt="Two graphs for hydrochloric acid at 25 degrees Celsius against the concentration from 0 to 6.5 moles in a litre. "
            "Left: the conductivity rises from 0, is largest at 5.5 with 84 siemens per metre, and falls a little. Right: "
            "the molar conductivity falls all the way from 425 to 128.")
def per_mole(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 7), (0, 100), box=(0.95, 1.2, 6.0, 5.7))
    f.axes("", "", "", "", xticks=range(0, 8), yticks=(0, 20, 40, 60, 80, 100), over=0.15)
    names(c, f, "concentration in mol/L", r"$\kappa$ in S/m", up=0.25)
    pts = [f(m, k) for m, k in KAPPA]
    c.path([f(0, 0), *pts], color="accent", width=0.9)
    measured(c, pts, "#0F6868", r=0.075)
    g = ph.Frame(c, (0, 7), (0, 450), box=(8.0, 1.2, 13.05, 5.7))
    g.axes("", "", "", "", xticks=range(0, 8), yticks=(0, 100, 200, 300, 400), over=0.15)
    names(c, g, "concentration in mol/L", r"$\Lambda$ in $10^{-4}\ \mathrm{S\,m^2/mol}$", up=0.25)
    pts = [g(m, v) for m, v in DATA]
    c.path(pts, color="accent", width=0.9)
    measured(c, pts, "#0F6868", r=0.075)
