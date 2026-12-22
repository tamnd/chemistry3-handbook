"""F3, Chapter 5, fig:bud-flask-between-two-temperatures. The volume of the same water against the temperature."""

from math import sqrt

from _f3_05 import LATER, MEAN, READ, WATER

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph

V = {t: 100 * WATER[20] / d for t, d in WATER.items() if 14 <= t <= 26}
HALF = (V[23] - V[17]) / 2
assert f"{V[23] - V[17]:.2f} {HALF:.3f} {HALF / sqrt(3):.3f} {0.08 / sqrt(6):.3f}" == "0.12 0.062 0.036 0.033"
assert f"{sqrt(HALF ** 2 / 3 + 0.08 ** 2 / 6):.3f}" == "0.048"


@figure("f3-05-flask-between-two-temperatures", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A curve that rises from 99.90 millilitres at 14 degrees Celsius over 100 at 20 degrees to 100.14 at 26 degrees. A flat band from "
            "99.92 to 100.08 is what the maker allows. Thin upright lines at 17 and 23 degrees mark the room, where the curve goes from 99.94 "
            "to 100.07.")
def flask_between_two_temperatures(c):
    f = ph.Frame(c, (14, 26), (99.88, 100.16))
    c.polygon([f(14, 99.92), f(26, 99.92), f(26, 100.08), f(14, 100.08)], color=None, fill=tint(LATER, 0.8), layer=BACK)
    f.axes("", "", xticks=(14, 17, 20, 23, 26), yticks=(99.9, 100.0, 100.1), over=(0, 0))
    for t in (17, 23):
        c.segment(f(t, 99.88), f(t, 100.13), color=MEAN, width=0.7)
    c.text(f(20, 100.13), "the room", pos="center", color=MEAN)
    c.text(f(20.3, 99.94), "maker: ±0.08 mL", pos="center", color=LATER)
    c.text(f(14, 100.168), "volume, mL", pos="right", gap=0)
    c.text(f(20, 99.842), "temperature, °C", pos="center")
    c.path([f(t, v) for t, v in sorted(V.items())], color=READ, width=1.6)
    c.points([f(t, v) for t, v in V.items()], color=READ, r=2.0)
