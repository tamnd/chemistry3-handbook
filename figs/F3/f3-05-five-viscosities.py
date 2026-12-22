"""F3, Chapter 5, fig:bud-five-viscosities. Five values for the viscosity of air, and the one that the charge of today asks for."""

from _f3_05 import MEAN, READ, SPREAD, across

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

FIVE = (("Rapp, 1913", 1.8227), ("Gilchrist, 1913", 1.8257), ("Hogg, 1905", 1.8227), ("Tomlinson, 1886", 1.8258),
        ("Grindley and Gibson, 1908", 1.8232))
CENTRE = sum(v for _, v in FIVE) / 5
ASKED = 1.8240 * (1.602176634 * 2.99792458 / 4.774) ** (2 / 3)
assert f"{CENTRE:.4f} {ASKED:.4f} {100 * (1.8258 / 1.8227 - 1):.2f} {ASKED / 1.8240:.4f}" == "1.8240 1.8314 0.17 1.0041"


@figure("f3-05-five-viscosities", size=(FULL * 0.9, 2.3), aspect="auto", kind="graph",
        alt="Five rows with one point each on an axis of the viscosity from 1.820 to 1.834. The points lie between 1.8227 and 1.8258, inside a "
            "band of 0.1 percent around their mean 1.8240. A dashed line at 1.8314 is far to the right of all of them.")
def five_viscosities(c):
    f = ph.Frame(c, (1.8115, 1.8335), (-0.2, 6.6))
    a, b = f(CENTRE * 0.999, 0.6), f(CENTRE * 1.001, 5.9)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=None, fill=tint(SPREAD, 0.85), layer=BACK)
    for i, (name, v) in enumerate(FIVE):
        y = 5.3 - i
        c.text(f(1.8197, y), name, pos="left", gap=0)
        c.point(f(v, y), color=READ, r=3.0)
    c.segment(f(CENTRE, 0.6), f(CENTRE, 5.9), color=SPREAD, width=0.9)
    c.text(f(CENTRE, 6.25), "mean ± 0.1" + r"\%", pos="center", color=SPREAD)
    c.segment(f(ASKED, 0.6), f(ASKED, 5.9), color=MEAN, width=1.2, dash="dashed")
    c.text(f(ASKED, 6.25), "asked for today", pos="center", color=MEAN)
    across(c, f, 1.8205, 1.8335, (1.822, 1.824, 1.826, 1.828, 1.830, 1.832), "{:.3f}", "viscosity of air at 23 °C, in 0.00001 Pa s", y=0.6,
           dy=0.12, down=0.5, below=1.2)
