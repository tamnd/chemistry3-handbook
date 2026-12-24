"""P7, Chapter 6, fig:ent-problem-two-lines. Two lines of an invented cell for a problem."""

from _p7 import page
from _p7_06 import F, graph, say

from chb.figlib import figure

W = 4.24


def upper(t):
    return 5 - 0.150 * t


def lower(t):
    return -0.100 * t


assert round((upper(0) - lower(0)) * 1e6 / F, 1) == 51.8 and round((upper(60) - lower(60)) * 1e6 / F, 1) == 20.7 and abs(upper(100) - lower(100)) < 1e-9


@figure("p7-06-problem-two-lines", size=(W, 2.6), kind="graph",
        alt="Two falling straight lines of the Gibbs energy against the temperature. The left side of the reaction falls from 5 kilojoules for each mole at 0 degrees Celsius to -4 at 60. The right side "
            "falls from 0 to -6.")
def lines(c):
    page(c, W, 2.6)
    f = graph(c, (0, 60), (-8, 6), (1.5, 1.25, 7.9, 5.7), (0, 20, 40, 60), (-8, -6, -4, -2, 0, 2, 4, 6), "temperature, °C", "Gibbs energy, kJ/mol", yl=["−8", "−6", "−4", "−2", "0", "2", "4", "6"])
    f.curve(upper, 0, 60, width=1.7, color="ink")
    f.curve(lower, 0, 60, width=1.7, color="accent")
    say(c, f(60, -4), "left side", gap=5)
    say(c, f(60, -6), "right side", gap=5, color="accent")
