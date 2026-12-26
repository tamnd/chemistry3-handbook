"""T1, Chapter 8, Section 2. The enthalpy of water with two zeros. The step from 40 to 60 degrees Celsius is the same."""

from _t1 import ENERGY, MASS, page, words
from _t1_08 import GREY, dot, plot

from chb.figlib import FULL, figure

H = 2.7
CP = 4.18
STEP = CP * 20
assert f"{STEP:.1f}" == "83.6" and f"{CP * 60:.1f}" == "250.8" and f"{CP * 35:.1f}" == "146.3"


@figure("t1-08-the-zero-does-not-matter", size=(FULL, H), kind="graph",
        alt="The enthalpy of liquid water against its temperature from 0 to 100 degrees Celsius, twice. The upper line is zero at 0 degrees, the lower one at 25 degrees. They are parallel and lie 104.5 kilojoules apart. The step from 40 to 60 degrees is 83.6 kilojoules for one kilogram on both lines.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.25, 11.2, 5.7), (0, 100), (-110, 420), range(0, 101, 20), (-100, 0, 100, 200, 300, 400), "Temperature, °C",
              "Enthalpy $h$, kJ/kg", ytick=lambda v: f"${v}$")
    c.segment(at(0, 0), at(100, 0), color=GREY, width=0.7, dash="dashed")
    for zero, colour, name in ((0, ENERGY, "zero at 0 °C"), (25, MASS, "zero at 25 °C")):
        f = lambda t: CP * (t - zero)
        c.segment(at(0, f(0)), at(100, f(100)), color=colour, width=1.7)
        words(c, *at(101, f(100)), name, pos="right", colour=colour)
        dot(c, at(zero, 0), colour, fill="white")
        a, b, corner = at(40, f(40)), at(60, f(60)), at(60, f(40))
        c.path([a, corner, b], color=colour, width=1.1)
        words(c, corner[0] + 0.05, (corner[1] + b[1]) / 2, f"{STEP:.1f}", pos="right", colour=colour)
        dot(c, a, colour)
        dot(c, b, colour)
