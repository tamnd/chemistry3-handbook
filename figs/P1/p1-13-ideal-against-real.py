"""P1, Chapter 13, fig:gas-ideal-against-real. Carbon dioxide at 300 K: the law, the equation of van der Waals, five measured
points. The moving figure ideal-against-real has sliders for the two constants."""

from _p1_13 import AIR, MARK, PUSH
from _p1_13_real import R, VOLUME, A, B, T, waals

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = [(v, p) for p, v in VOLUME["CO2"].items() if p >= 20]
MISS = [waals(v, A, B) - p for v, p in POINTS]
assert len(POINTS) == 5 and round(max(MISS), 1) == 2.9 and round(R * T / 0.2414, 1) == 103.3


@figure("p1-13-ideal-against-real", size=(FULL, 2.9), kind="graph",
        alt="Pressure of carbon dioxide at 300 kelvin against the volume of one mole. The dashed curve of the simple law goes "
            "far above the five measured points when the volume is small: 103 bar where 60 bar are measured. The curve of van "
            "der Waals goes through the points or a little above them.")
def ideal_against_real(c):
    f = ph.Frame(c, (0, 1.2), (0, 100), box=(0, 0, 14.5, 6.2))
    f.axes("V_\\mathrm{m}", "p", "L/mol", "bar", [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], [0, 20, 40, 60, 80, 100], grid=False)
    f.curve(lambda v: R * T / v, 0.2495, 1.2, color=MARK, dash="dashed", width=1.3)
    f.curve(lambda v: waals(v, A, B), 0.19, 1.2, color=PUSH, width=1.4)
    for q in POINTS:
        c.point(f(*q), color=AIR, r=3.0)
    c.label(f(0.345, 85), "pV_\\mathrm{m}=RT", color=MARK, pos="right")
    c.text(f(0.115, 58), "van der Waals", color=PUSH, pos="center", size="footnotesize")
    c.text(f(0.36, 30), "measured", color=AIR, pos="left")
