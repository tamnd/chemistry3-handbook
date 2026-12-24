"""P7, Chapter 1, fig:mob-strong-and-weak. Hydrochloric and ethanoic acid at 18 degrees Celsius."""

import math

from _p7 import STRUT, measured, page
from _p7_01 import names, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TABLE = [(r["substance"], float(r["c_mmol_L"]), float(r["Lambda_18C"])) for r in rows("ions-1920", "table-422")]
STRONG = [(c, v) for s, c, v in TABLE if s == "HCl" and c > 0]
WEAK = [(c, v) for s, c, v in TABLE if s == "CH3COOH" and c > 0]
LIMIT = {s: v for s, c, v in TABLE if c == 0}
KA = sum(c / 1000 * (v / LIMIT["CH3COOH"]) ** 2 / (1 - v / LIMIT["CH3COOH"]) for c, v in WEAK) / len(WEAK)
assert round(1e5 * KA, 2) == 1.84 and LIMIT["CH3COOH"] == 347.0


def weak(s):
    """The molar conductivity of ethanoic acid at the root s of the concentration in mol/L."""
    c = s * s
    a = 1.0 if c == 0 else (-KA + math.sqrt(KA * KA + 4 * KA * c)) / (2 * c)
    return LIMIT["CH3COOH"] * a


assert all(abs(weak(math.sqrt(c / 1000)) / v - 1) < 0.01 for c, v in WEAK)


@figure("p7-01-strong-and-weak", size=(FULL, 3.0), kind="graph",
        alt="The molar conductivity at 18 degrees Celsius against the root of the concentration. Hydrochloric acid: points between "
            "350 and 374 on a line that rises gently to 379 at the left edge. Ethanoic acid: points below 15, and a curve that "
            "lies near zero and shoots up to 347 only at the left edge.")
def strong_and_weak(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 0.34), (0, 400), box=(1.3, 1.2, 9.6, 6.6))
    f.axes("", "", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), yticks=(0, 100, 200, 300, 400), over=0.2)
    names(c, f, r"$\sqrt{c}$ with $c$ in mol/L", r"$\Lambda$ in $10^{-4}\ \mathrm{S\,m^2/mol}$", up=0.3)
    blue, brown = "#1D4ED8", "#B45309"
    xs = [0.34 * (k / 400) ** 2 for k in range(401)]
    c.path([f(x, weak(x)) for x in xs], color=brown, width=1.2, dash="dashed")
    line = [(0, LIMIT["HCl"]), *[(math.sqrt(m / 1000), v) for m, v in STRONG]]
    c.path([f(*p) for p in line], color=blue, width=1.0)
    measured(c, [f(*p) for p in line[1:]], blue, r=0.085)
    measured(c, [f(math.sqrt(m / 1000), v) for m, v in WEAK], brown, r=0.085)
    c.text(f(0.34, 352) + (0.2, 0), STRUT + "hydrochloric acid", pos="right", color=blue, gap=0)
    c.text(f(0.34, 6) + (0.35, 0.35), STRUT + "ethanoic acid", pos="right", color=brown, gap=0)
    c.arrow(f(0.075, 235), f(0.004, LIMIT["CH3COOH"] - 6), color="muted", width=0.8)
    c.text(f(0.078, 228), STRUT + "the limit of ethanoic acid, 347", pos="right", gap=0)
    c.arrow(f(0.09, 110), f(0.012, weak(0.0105)), color="muted", width=0.8)
    c.text(f(0.093, 110), STRUT + "no point of the table lies here", pos="right", gap=0)
