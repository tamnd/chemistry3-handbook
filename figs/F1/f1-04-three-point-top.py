"""F1, Chapter 4, fig:slo-three-point-top. A parabola through three densities of water, with its slope below."""

from _f1_04 import AIR, DENSITY, OTHER, SLOPE, TOP, WARMTH

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LEFT, MID, RIGHT = (float(y) for y in DENSITY[2:5])
assert [float(t) for t in WARMTH[2:5]] == [3, 4, 5] and [round(y, 4) for y in (LEFT, MID, RIGHT)] == [999.9672, 999.9749, 999.9666]
BEND, AT4 = RIGHT - 2 * MID + LEFT, (RIGHT - LEFT) / 2          # the change of the slope for one degree, and the slope at 4 °C


def below(t):
    """The parabola, as the distance from the reading at 4 °C in g/m³."""
    return 1000 * (AT4 * (t - 4) + BEND * (t - 4) ** 2 / 2)


def slope(t):
    """The slope of the parabola in g/m³ for one degree."""
    return 1000 * (AT4 + BEND * (t - 4))


assert abs(slope(TOP)) < 1e-6 and round(TOP, 2) == 3.98
assert abs(below(3) - 1000 * (LEFT - MID)) < 1e-6 and abs(below(5) - 1000 * (RIGHT - MID)) < 1e-6
assert abs(slope(3.5) - 1000 * (MID - LEFT)) < 1e-6 and abs(slope(4.5) - 1000 * (RIGHT - MID)) < 1e-6


@figure("f1-04-three-point-top", size=(WIDE, 3.5), kind="graph",
        alt="Two graphs against the temperature from 2.6 to 5.4 degrees Celsius. Above, a parabola goes through the densities at 3, 4 "
            "and 5 degrees. Below, its slope is a straight line that falls. It goes through the two mean slopes, plus 7.7 at 3.5 "
            "degrees and minus 8.3 at 4.5 degrees, and it is zero at 3.98 degrees, where the parabola has its top.")
def three_point_top(c):
    f = ph.Frame(c, (2.6, 5.4), (-17, 3), box=(0, 5.3, 11.5, 9.2))
    f.axes("", "", "", "", xticks=(3, 4, 5), yticks=(-15, -10, -5, 0), over=0.3)
    c.curve(f.fn(below, 2.6, 5.4), color=AIR, width=1.6)
    for a, b in ((3, 4), (4, 5)):
        c.segment(f(a, below(a)), f(b, below(b)), color=SLOPE, width=1.0, dash="dashed")
    for t in (3, 4, 5):
        c.point(f(t, below(t)), color=AIR, r=2.8)
    c.text((0.1, 9.85), "density minus the one at 4 °C (g/m³)", pos="right", color=AIR, gap=0)
    g = ph.Frame(c, (2.6, 5.4), (-24, 24), box=(0, 0, 11.5, 3.7))
    g.axes("", "", "", "", xticks=(3, 4, 5), yticks=(-20, 0, 20), over=0.3)
    c.segment(g(2.6, 0), g(5.4, 0), color="muted", width=0.7)
    c.segment(g(2.6, slope(2.6)), g(5.4, slope(5.4)), color=SLOPE, width=1.4)
    for t in (3.5, 4.5):
        c.point(g(t, slope(t)), color=SLOPE, r=2.8)
    c.text(g(3.5, slope(3.5)), "+7.7", pos="above right", color=SLOPE, gap=3)
    c.text(g(4.5, slope(4.5)), "−8.3", pos="above right", color=SLOPE, gap=3)
    c.segment(f(TOP, below(TOP)), f(TOP, -17), color=OTHER, width=0.9, dash="dashed")
    c.segment(g(TOP, 24), g(TOP, 0), color=OTHER, width=0.9, dash="dashed")
    c.point(g(TOP, 0), color=OTHER, r=2.8)
    c.text(g(TOP - 0.05, -9), "3.98 °C", pos="left", color=OTHER, gap=0)
    c.text((0.1, 4.3), "slope (g/m³ for each degree)", pos="right", color=SLOPE, gap=0)
    c.text((11.5, -1.25), "temperature (°C)", pos="left", gap=0)
