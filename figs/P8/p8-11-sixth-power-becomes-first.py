"""P8, Chapter 11, fig:dlv-sixth-becomes-first. The pull of two molecules and of two balls, both set to 1 at a distance of 1 nm"""

from _p8_11 import BLUE, RED, Paper, page, pull, words

from chb.figlib import figure


@figure("p8-11-sixth-power-becomes-first", size=(5.3, 2.9), kind="graph", aspect="auto",
     alt="A graph with both axes in steps of ten. From 1 to 10 nanometres the line for two molecules falls steeply from 1 to a millionth. The line for two balls falls gently from 1 to a tenth.")
def sixth_power_becomes_first(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (2.1, 12.9), (1.25, 6.6), (1, 10), (1e-6, 1), True, True)
    p.bottom([1, 2, 3, 5, 10], "distance or gap in nm", grid=True)
    p.left([1, 1e-2, 1e-4, 1e-6], "pull energy, 1 at a distance of 1 nm", ["1", "1/100", "1/10,000", "1/1,000,000"], grid=True)
    p.curve(lambda x: 1 / x, 1, 10, color=RED, width=2.2)
    p.curve(lambda x: x ** -6.0, 1, 9.999, color=BLUE, width=2.2, dash="dashed")
    words(c, 10.0, 6.25, "two balls, $1/h$", colour=RED, size="small")
    words(c, 6.6, 3.0, ["two molecules,", "$1/d^6$"], colour=BLUE, size="small")
