"""P7, Chapter 10, fig:duk-walk-the-duck. A point on the curve and the liquid at the same moment. The moving figure is p7-walk-the-duck."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_10 import draw, duck, moment, names, profile, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
K = moment(CURVE, N, 28.5)
XS = [1.5 * k for k in range(101)]
GONE = [profile(K, 1e-6 * x) for x in XS]
assert abs(GONE[0] - 0.75) < 0.01


@figure("p7-10-walk-the-duck", size=(FULL, 3.1), kind="graph",
        alt="Two graphs. Left: a duck with a dot at its first peak, 28 millivolts past the middle. Right: at this moment the partner has 25 percent of the full concentration at the metal and climbs to the full one within "
            "about 60 micrometres; the product, dashed, is its mirror picture and falls from 75 percent to zero.")
def walk(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-200, 200), (-200, 250), box=(1.35, 1.25, 6.15, 6.6))
    f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    draw(c, f, [(x, 1000 * y) for x, y in CURVE], N)
    spot(c, f, 28.5, 1000 * CURVE[K - 1][1], r=0.12)
    g = ph.Frame(c, (0, 150), (0, 1.1), box=(7.6, 1.25, 12.8, 6.6))
    g.axes("", "", "", "", xticks=(0, 50, 100, 150), yticks=(0, 0.5, 1), over=0.12)
    names(c, g, "distance from the metal, µm", "part of the full concentration", down=0.85, up=0.2)
    g.curve((XS, [1 - s for s in GONE]), color=REDUCED, width=2.3)
    g.curve((XS, GONE), color=OXIDIZED, width=2.0, dash="dashed")
    c.text(g(75, 0.93), STRUT + "partner", pos="below", gap=3, color=REDUCED)
    c.text(g(45, 0.2), STRUT + "product", pos=45, gap=3, color=OXIDIZED)
