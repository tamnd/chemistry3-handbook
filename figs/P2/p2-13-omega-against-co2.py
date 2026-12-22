"""P2, Chapter 13, fig:sea-omega-against-co2. What the air above it does to the saturation of the sea water at 25 degrees."""

from _p2_13 import ACID, CARB, GAS, constants, omega, shares, tint, under_air

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

K = constants(25, 35)


def om(p):
    h, c = under_air(2305e-6, p * 1e-6, K)
    return omega(shares(h, K)[2] * c, 25, 35)


assert [round(om(p), 2) for p in (282, 330, 406.5, 560, 800)] == [4.16, 3.80, 3.34, 2.70, 2.09]
assert abs(om(1966.5) - 1) < 1e-3


@figure("p2-13-omega-against-co2", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="A falling curve that gets flatter. Saturation of aragonite at 25 degrees against the carbon dioxide of the air from 200 "
            "to 2200 microatmospheres. Dots: 1800 with 4.2, 1988 with 3.8, 2023 with 3.3, then 560 with 2.7 and 800 with 2.1. "
            "The curve meets the line of 1 near 1970. Below this line aragonite dissolves.")
def omega_against_co2(c):
    f = pl.Frame(c, (0, 2200), (0, 5))
    a, b = f(0, 0), f(2200, 1)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(ACID, 0.85), layer=BACK)
    f.axes("p\\mathrm{CO_2}", "\\Omega", xunit="µatm", xticks=range(0, 2001, 500), yticks=(0, 1, 2, 3, 4))
    c.segment(f(0, 1), f(2200, 1), color=ACID, width=0.9, dash="dashed")
    c.text(f(40, 0.5), "aragonite dissolves", pos="right", gap=0, color=ACID)
    f.curve(om, 200, 2200, color=CARB, width=1.8)
    for p, words, col in ((282, "1800", GAS), (330, "1988", GAS), (406.5, "2023", GAS), (560, "twice the air of 1800", "muted"),
                          (800, "800", "muted")):
        c.points([f(p, om(p))], color=col, r=2.6)
        c.text(f(p + 25, om(p) + 0.14), words, pos="right", gap=0.02, color=col)
