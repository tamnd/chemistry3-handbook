"""F1, Chapter 5, fig:are-lab-over-t. The heat capacity of ice divided by the temperature, with the five wide strips."""

from _f1_05 import AREA, CURVE, GAP, TABLE, TABLE_S

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-ice-over-t", size=(WIDE, 2.8), kind="graph",
        alt="The heat capacity of ice divided by the temperature, against the temperature. From 0.10 at 20 kelvin it climbs steeply to a "
            "top of 0.16 near 70 kelvin and then falls slowly to 0.14 at 270 kelvin. The slanted top of the first of five strips cuts "
            "off a piece below the curve, marked brown. Below 20 kelvin a dashed curve goes down to zero.")
def ice_over_t(c):
    f = ph.Frame(c, (0, 290), (0, 0.19), box=(0, 0, 11.6, 6.0))
    rows, wide = TABLE_S[:26], TABLE_S[:26][::5]
    assert max(rows, key=lambda p: p[1])[0] == 70
    c.polygon([f(20, 0), *(f(*p) for p in rows), f(270, 0)], fill=tint(GAP, 0.35), color="none", width=0)
    c.polygon([f(20, 0), *(f(*p) for p in wide), f(270, 0)], fill=tint(AREA, 0.65), color="none", width=0)
    a = TABLE[0][1] / 20 ** 3
    f.axes("", "", "", "", xticks=(20, 70, 120, 170, 220, 270), yticks=(0, 0.05, 0.1, 0.15), over=0.3)
    c.path([f(t, a * t * t) for t in range(21)], color=CURVE, width=1.2, dash="dashed")
    for t, h in wide:
        c.segment(f(t, 0), f(t, h), color=AREA, width=0.9)
    c.path([f(*p) for p in rows], color=CURVE, width=1.4)
    c.path([f(*p) for p in wide], color=AREA, width=1.0)
    for t, h in wide:
        c.point(f(t, h), color=CURVE, r=2.6)
    c.text((0.1, 6.6), "heat capacity over temperature (J/K for each K)", pos="right", gap=0)
    c.text((11.6, -1.25), "temperature (K)", pos="left", gap=0)
