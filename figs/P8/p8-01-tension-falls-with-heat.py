from _p8 import EDGE, GREY, STRUT, WATER, dot, page
from _p8_drop import table, water

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p8-01-tension-falls-with-heat", size=(FULL, 2.7), kind="graph",
        alt="The surface tension of water against temperature. Measured points lie on one line that falls from 76 millinewtons per "
            "metre at 0 degrees to 59 at 100 degrees and reaches zero at 374 degrees.")
def falls(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 400), (0, 80), box=(1.4, 1.25, 12.8, 6.2))
    f.axes("", "", xticks=range(0, 401, 50), yticks=range(0, 81, 20), over=0.15)
    ts = [373.9 * n / 200 for n in range(201)]
    f.curve((ts, [water(t) for t in ts]), color=WATER, width=1.6)
    for q in table("water-tension", "extract", "tension.csv"):
        dot(c, f(float(q["t_C"]), float(q["gamma_mN_m"])), EDGE, 0.055)
    dot(c, f(373.95, 0), "ink", 0.1)
    c.text(f(373.95, 0) + (0.05, 0.2), STRUT + "374 °C", pos="above", gap=2)
    c.path([f(100, 0), f(100, 80)], color=GREY, width=0.9, dash="dashed")
    c.text(f(50, 8), STRUT + "kitchen", color=GREY)
    c.text(f(200, 0) - (0, 0.85), STRUT + "temperature, °C")
    c.text((1.6, 6.45), STRUT + "surface tension of water, mN/m", pos="right", gap=0)
