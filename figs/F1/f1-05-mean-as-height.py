"""F1, Chapter 5, fig:are-mean-as-height. The heat capacity of ice and the rectangle with the same area."""

from _f1_05 import AREA, CURVE, GAP, HEAT, MEAN_CP, WAY

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-mean-as-height", size=(WIDE, 2.8), kind="graph",
        alt="The heat capacity of one mole of ice from 20 to 273 kelvin, and a level line at 21.2 joules per kelvin. Left of 143 kelvin "
            "the curve is below the line, and the space between them is brown. Right of it the curve is above the line, and that "
            "area is green. Both areas have the same size.")
def mean_as_height(c):
    f = ph.Frame(c, (0, 280), (0, 42), box=(0, 0, 11.6, 6.0))
    k = next(i for i, p in enumerate(WAY) if p[1] > MEAN_CP)
    (t0, h0), (t1, h1) = WAY[k - 1], WAY[k]
    cross = t0 + (t1 - t0) * (MEAN_CP - h0) / (h1 - h0)
    assert round(cross) == 143
    left, right = [*WAY[:k], (cross, MEAN_CP)], [(cross, MEAN_CP), *WAY[k:]]
    sizes = [sum(((p[1] + q[1]) / 2 - MEAN_CP) * (q[0] - p[0]) for p, q in zip(s, s[1:], strict=False)) for s in (left, right)]
    assert abs(sum(sizes)) < 1e-6 * HEAT
    c.polygon([f(20, 0), *(f(t, min(h, MEAN_CP)) for t, h in [*left, *right]), f(273.15, 0)], fill=tint(AREA, 0.82), color="none",
              width=0)
    c.polygon([f(20, MEAN_CP), *(f(*p) for p in left)], fill=tint(GAP, 0.6), color="none", width=0)
    c.polygon([*(f(*p) for p in right), f(273.15, MEAN_CP)], fill=tint(AREA, 0.45), color="none", width=0)
    f.axes("", "", "", "", xticks=(20, 70, 120, 170, 220, 270), yticks=(0, 10, 20, 30, 40), over=0.3)
    c.path([f(*p) for p in WAY], color=CURVE, width=1.7)
    c.path([f(20, 0), f(20, MEAN_CP), f(273.15, MEAN_CP), f(273.15, 0)], color=GAP, width=1.2)
    c.text(f(24, 24.2), "mean 21.2 J/K", pos="right", color=GAP, gap=0)
    c.text((0.1, 6.6), "heat capacity (J/K)", pos="right", gap=0)
    c.text((11.6, -1.25), "temperature (K)", pos="left", gap=0)
