"""F1, Chapter 6, fig:var-three-slopes. Pressure, volume and temperature in a ring, with the three slopes of the gas."""

import math

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, P0, R, T0, V0

from chb.figlib import WIDE, figure

DP_DT, DT_DV, DV_DP = 1000 * R / V0, T0 / V0, -V0 / P0 / 1000        # mbar/K at V, K/L at p, L/mbar at T
assert (round(DP_DT, 2), round(DT_DV, 1), round(DV_DP, 4)) == (4.16, 15.0, -0.0160)
assert math.isclose(DP_DT * DT_DV * DV_DP, -1)


@figure("f1-06-three-slopes", size=(WIDE, 2.55), kind="drawing",
        alt="The letters T, p and V stand at the corners of a triangle. An arrow from T to p has the slope of p with T at constant V, "
            "4.16 millibar per kelvin. An arrow from V to T has the slope of T with V at constant p, 15.0 kelvin per litre. An arrow "
            "from p to V has the slope of V with p at constant T, minus 0.0160 litres per millibar. In the middle: the product is minus "
            "one.")
def three_slopes(c):
    at = {"T": (-2.4, 0.0), "p": (0.0, 3.7), "V": (2.4, 0.0)}
    for q in at.values():
        c.circle(q, 0.42, fill="white", color="ink", width=0.9)
    for k, q in at.items():
        c.label(q, k, pos="center", size="large")
    for a, b, color in (("T", "p", HOLD_V), ("p", "V", HOLD_T), ("V", "T", HOLD_P)):
        (x0, y0), (x1, y1) = at[a], at[b]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        c.arrow((x0 + 0.55 * ux, y0 + 0.55 * uy), (x1 - 0.55 * ux, y1 - 0.55 * uy), color=color, width=1.8)
    c.label((-1.55, 2.1), rf"\left(\frac{{\partial p}}{{\partial T}}\right)_{{\!V}} = {DP_DT:.2f}\ \mathrm{{mbar/K}}", pos="left", color=HOLD_V)
    c.label((1.55, 2.1), rf"\left(\frac{{\partial V}}{{\partial p}}\right)_{{\!T}} = {DV_DP:.4f}\ \mathrm{{L/mbar}}", pos="right", color=HOLD_T)
    c.label((0, -0.75), rf"\left(\frac{{\partial T}}{{\partial V}}\right)_{{\!p}} = {DT_DV:.1f}\ \mathrm{{K/L}}", pos="center", color=HOLD_P)
    c.text((0, 1.35), "product", pos="center")
    c.label((0, 0.85), "-1", pos="center", size="large")
