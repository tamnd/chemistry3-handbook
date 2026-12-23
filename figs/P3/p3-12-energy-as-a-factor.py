"""P3, Chapter 12, fig:ext-energy-as-a-factor. What an energy is worth as a factor in the constant."""

import math

from _p3_12 import GIBBS, dot, page, ph, rt, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
CASES = ((298.15, "25 °C", 0.0), (500, "500 K", 0.25), (1000, "1000 K", 0.45))


def tens(energy, kelvin):
    return energy / (rt(kelvin) * math.log(10))


assert round(10 ** tens(20, 298.15), -2) == 3200 and round(1 / tens(1, 298.15), 2) == 5.71 and round(1 / tens(1, 1000), 1) == 19.1


@figure("p3-12-energy-as-a-factor", size=(FULL, 2.8), kind="graph",
        alt="Three straight lines from the point of 0 kJ/mol and a factor of 1, on a scale of powers of ten. At 25 degrees Celsius the "
            "line reaches a factor of 3200 at 20 kJ/mol. At 500 K it is about 120 there, and at 1000 K about 11.")
def as_factor(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 40), (0, 7), box=(1.6, 0.95, 10.6, 6.3))
    f.axes("\\text{energy}", "\\text{factor in }K", "kJ/mol", "", xticks=(0, 5, 10, 15, 20, 25, 30, 35, 40), yticks=range(8),
           yticklabels=("1", "10", "100", "1000", "10⁴", "10⁵", "10⁶", "10⁷"))
    for t, name, k in CASES:
        end = min(40, 7 / tens(1, t))
        c.path([f(0, 0), f(end, tens(end, t))], color=tint(GIBBS, k), width=2.0)
        words(c, f(end, tens(end, t)), name, pos="right", color=GIBBS, gap=5)
    c.segment(f(20, 0), f(20, tens(20, 298.15)), color="muted", width=0.8, dash="dashed")
    for (t, _, _), v in zip(CASES, ("3200", "120", "11"), strict=True):
        dot(c, f(20, tens(20, t)))
        words(c, f(20, tens(20, t)), v, pos="above left", gap=2)
