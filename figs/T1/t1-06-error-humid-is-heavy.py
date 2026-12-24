"""T1, Chapter 6, the wrong ideas. The density of dry and of saturated air at 101.325 kPa, by the ideal gas law."""

from _t1 import page
from _t1_06 import GREY, P, WATER, dot, p_star, plot, tint, words
from _t1_numbers import AIR_MOLAR, MOLAR

from chb.figlib import BACK, FULL, figure

H = 3.3


def density(t, share):
    """kg in 1 m³ of air with the relative humidity `share`, with the molar mass of dry air as the chapter uses it, 28.97 g/mol."""
    w = share * p_star(t)
    return ((P - w) * round(AIR_MOLAR, 2) + w * MOLAR["H2O"]) / (8.314462618 * (t + 273.15))


assert (f"{density(30, 0):.3f}", f"{density(30, 1):.3f}") == ("1.165", "1.146")


@figure("t1-06-error-humid-is-heavy", size=(FULL, H), kind="graph",
        alt="A graph of the density of air from 0 to 40 degrees Celsius. The line of dry air falls from 1.29 to 1.13 kilograms in a cubic metre. The line of saturated air lies below it, nearly at the same place at 0 degrees and clearly lower at 40 degrees, with 1.10. At 30 degrees the two have 1.165 and 1.146.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.45, 11.0, 7.3), (0, 40), (1.05, 1.30), range(0, 41, 10), (1.05, 1.10, 1.15, 1.20, 1.25, 1.30), "temperature, °C",
              "mass of 1 m³ of air, kg", True, ytick=lambda v: f"{v:.2f}")
    dry, wet = ([at(k / 2, density(k / 2, s)) for k in range(81)] for s in (0, 1))
    c.path([*dry, *reversed(wet)], closed=True, color=None, fill=tint(WATER, 0.85), layer=BACK)
    c.curve(dry, color=GREY, width=1.8)
    c.curve(wet, color=WATER, width=1.8)
    words(c, dry[-1][0] + 0.05, dry[-1][1], "dry", pos="right", colour="mutedtext")
    words(c, wet[-1][0] + 0.05, wet[-1][1], "saturated", pos="right", colour=WATER)
    for s, colour, dx, dy in ((0, GREY, 0.45, 0.3), (1, WATER, -0.5, -0.3)):
        p = at(30, density(30, s))
        dot(c, p, colour)
        words(c, p[0] + dx, p[1] + dy, f"{density(30, s):.3f}")
    words(c, *at(3, 1.075), ["The scale begins at 1.05,", "so the gap looks too large."], pos="right", colour="mutedtext")
