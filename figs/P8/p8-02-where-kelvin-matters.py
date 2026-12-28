import math

from _p8 import EDGE, GREY, STRUT, WATER, dot, page
from _p8_curve import beside, kelvin, under

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

L = kelvin(25)
SIZES = [("raindrop", 1e6, "above right"), ("drop of fog", 1e4, "above left"), ("bacterium", 1e3, "above left"), ("virus", 50, "above left"),
         ("large protein", 5, "above left"), ("heap of 140 molecules", 1, "above left")]
more = lambda r: 100 * math.expm1(L / r)  # noqa: E731
assert f"{more(1e6):.4f}" == "0.0001" and f"{more(1e4):.2f}" == "0.01" and f"{more(50):.1f}" == "2.1"


@figure("p8-02-where-kelvin-matters", size=(FULL, 3.4), kind="graph",
        alt="Six points on axes in powers of ten. From left to right the radius falls and the extra vapour in percent rises. Raindrop "
            "of 1 millimetre 0.0001, fog of 10 micrometres 0.01, a ball like a bacterium of 1 micrometre 0.1, like a virus of 50 "
            "nanometres 2.1, like a large protein of 5 nanometres 23, a heap of 140 molecules of 1 nanometre 186 percent.")
def ladder(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (-6.4, 0.3), (-4.6, 3), box=(1.9, 1.45, 12.9, 8.0))
    f.axes("", "", xticks=range(-6, 1), xticklabels=[""] * 7, yticks=range(-4, 4), yticklabels=[""] * 8, grid=True)
    under(c, f, range(-6, 1), ["1 mm", "0.1 mm", "10 µm", "1 µm", "100 nm", "10 nm", "1 nm"], -4.6)
    beside(c, f, range(-4, 4), ["0.0001", "0.001", "0.01", "0.1", "1", "10", "100", "1000"], -6.4)
    run = [-6.4 + 6.7 * k / 200 for k in range(201)]
    f.curve((run, [math.log10(more(10 ** -v)) for v in run]), color=WATER, width=1.6)
    for name, r, pos in SIZES:
        p = f(-math.log10(r), math.log10(more(r)))
        dot(c, p, EDGE, 0.11)
        c.text(p, STRUT + name, pos=pos if name != "raindrop" else "below right", gap=4)
    c.text(f(-3, -4.6) - (0, 1.0), STRUT + "radius of the drop")
    c.text(f(-6.4, 3) + (0, 0.35), STRUT + "extra vapour, percent", pos="right", gap=0)
    c.text(f(-1.3, -2.9), STRUT + "a ball of water as large as each of these", color=GREY)
