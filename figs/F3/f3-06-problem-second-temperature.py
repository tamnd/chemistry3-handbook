"""F3, Chapter 6, fig:prp-problem-second-temperature. Two rates near each other and far apart, with the lines through their bars."""

from math import exp, log, log10, sqrt

from _f3_06 import LATER, MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

R, E, T1 = 8.314, 50e3, 298.15


def rate(t):
    """The rate as a multiple of the rate at 25 °C, for t in °C."""
    return exp(E / R * (1 / T1 - 1 / (t + 273.15)))


def doubt(t, u=0.05):
    """The uncertainty of the energy in kJ/mol when both rates are good to 5 percent."""
    return R * sqrt(2) * u / (1 / T1 - 1 / (t + 273.15)) / 1000


assert f"{rate(35):.1f} {rate(65):.0f} {doubt(35):.1f} {doubt(65):.1f}" == "1.9 11 5.4 1.5"
BAR = 4 * 0.05 / log(10)        # four times too long, on the axis of the powers of ten


@figure("f3-06-problem-second-temperature", size=(FULL * 0.95, 2.5), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two graphs of the rate against the temperature from 20 to 70 degrees, with the rate on an axis of factors. On the left the points are at 25 and "
            "35 degrees, and the steepest and the flattest line through their bars open like wide scissors. On the right the points are at 25 and 65 "
            "degrees, and the two lines stay close together.")
def problem_second_temperature(cs):
    for c, t2, word in zip(cs, (35, 65), ("10 K apart", "40 K apart"), strict=True):
        f = ph.Frame(c, (20, 70), (-0.5, 1.6))
        f.axes("", "", xticks=(20, 30, 40, 50, 60, 70), yticks=(0, log10(2), log10(5), 1), yticklabels=["1", "2", "5", "10"], over=(0, 0))
        c.text(f(45, -0.86), "temperature, in °C")
        c.text(f(20, 1.72), "rate (25 °C: 1)", pos="right", gap=0)
        y2 = log10(rate(t2))
        for sign, colour in ((1, MEAN), (-1, LATER)):
            slope = (y2 + 2 * sign * BAR) / (t2 - 25)
            start = -sign * BAR
            left, right = 20, 70
            while start + slope * (right - 25) > 1.6:
                right -= 0.1
            c.segment(f(left, start + slope * (left - 25)), f(right, start + slope * (right - 25)), color=colour, width=1.2, dash="dashed")
        for t, y in ((25, 0), (t2, y2)):
            c.segment(f(t, y - BAR), f(t, y + BAR), color=READ, width=2.4)
            c.point(f(t, y), r=2.8, color=READ)
        c.caption = word
