"""F3, Chapter 6, fig:prp-rate-step. The rate of a reaction with 50 kJ/mol near 25 °C."""

from math import exp

from _f3_06 import MEAN, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def rate(t):
    """The rate at t °C, as a multiple of the rate at 25 °C."""
    return exp(50000 / 8.314 * (1 / 298.15 - 1 / (273.15 + t)))


assert f"{rate(26):.3f} {100 * (rate(25.3) - 1):.0f} {50000 / 8.314 / 298.15:.0f}" == "1.070 2 20"


@figure("f3-06-rate-step", size=(FULL * 0.85, 2.5), aspect="auto", kind="graph",
        alt="A rising curve of the rate against the temperature from 22 to 28 degrees Celsius. One step from 25 to 26 degrees goes up to the curve and "
            "across to the side: from 1.00 to 1.07.")
def rate_step(c):
    f = ph.Frame(c, (22, 28.2), (0.78, 1.28))
    f.axes("", "", xticks=(22, 23, 24, 25, 26, 27, 28), yticks=(0.8, 0.9, 1.0, 1.1, 1.2), yticklabels=["0.8", "0.9", "1.0", "1.1", "1.2"], over=(0, 0))
    c.text(f(25, 0.675), "temperature, in °C")
    c.text(f(22, 1.315), "rate, in units of the rate at 25 °C", pos="right", gap=0)
    c.path([f(22 + 0.06 * i, rate(22 + 0.06 * i)) for i in range(101)], width=1.7)
    for t in (25, 26):
        c.segment(f(t, 0.78), f(t, rate(t)), color=READ, width=0.9, dash="dashed")
        c.segment(f(t, rate(t)), f(22, rate(t)), color=MEAN, width=0.9, dash="dashed")
    c.segment(f(25, 0.78), f(26, 0.78), color=READ, width=3.6)
    c.segment(f(22, 1.0), f(22, rate(26)), color=MEAN, width=3.6)
    c.text(f(26.12, 0.83), "1 °C", pos="right", gap=0, color=READ)
    c.text(f(22.1, 1.035), r"7\%", pos="right", gap=0, color=MEAN)
