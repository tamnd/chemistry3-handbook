from _p8 import EDGE, GREY, STRUT, WATER, page, tint
from _p8_drop import water

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


def heat(t):
    """T times the entropy of the surface, in mJ/m2."""
    return -(t + 273.15) * (water(t + 0.01) - water(t - 0.01)) / 0.02


for _t, _u in ((0, 113.8), (25, 117.9), (100, 130.8), (200, 145.7), (300, 145.6), (350, 121.2)):
    assert abs(water(_t) + heat(_t) - _u) < 0.15


@figure("p8-01-two-parts-of-the-price", size=(FULL, 2.7), kind="graph",
        alt="Energy of a square metre of water surface from 0 to 370 degrees, in two layers. The lower layer, the work, falls from 76 "
            "to nearly 0. The upper layer, the heat, grows. Their sum goes from 114 to 146 and falls only near the end.")
def two_parts(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 400), (0, 160), box=(1.4, 1.25, 12.8, 6.2))
    ts = [370 * n / 150 for n in range(151)]
    low, high = [water(t) for t in ts], [water(t) + heat(t) for t in ts]
    c.path([*f.pts(ts, low), f(370, 0), f(0, 0)], closed=True, color=None, fill=tint(WATER, 0.4), layer=BACK)
    c.path([*f.pts(ts, high), *reversed(f.pts(ts, low))], closed=True, color=None, fill=tint(WATER, 0.82), layer=BACK)
    f.axes("", "", xticks=range(0, 401, 50), yticks=range(0, 161, 40), over=0.15, grid=False)
    f.curve((ts, low), color=EDGE, width=1.6)
    f.curve((ts, high), color=EDGE, width=1.6)
    c.path([f(100, 0), f(100, 160)], color=GREY, width=0.9, dash="dashed")
    c.text(f(180, 18), STRUT + "work, $\\gamma$")
    c.text(f(200, 90), STRUT + "heat, $TS_A$")
    c.text(f(50, 148), STRUT + "kitchen", color=GREY)
    c.text(f(200, 0) - (0, 0.85), STRUT + "temperature, °C")
    c.text((1.6, 6.45), STRUT + "energy of the surface, mJ/m$^2$", pos="right", gap=0)
