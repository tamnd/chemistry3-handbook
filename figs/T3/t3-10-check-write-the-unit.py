"""T3, Chapter 10, fig:lca-check-unit. Four pairs for a check question."""

from _t3 import GREY, page, words

from chb.figlib import figure


@figure("t3-10-check-write-the-unit", size=(5.3, 3.0), kind="drawing",
        alt="A table with four pairs of things to compare. A: a lamp with a wire and a lamp with a diode. B: a paper cup and a cup of porcelain. C: a bus and a car. D: a glass bottle that comes back and a carton. Beside each an empty line for the unit.")
def fig(c):
    page(c, 5.3, 3.0)
    words(c, 3.4, 7.0, "two things")
    words(c, 10.0, 7.0, "your unit")
    rows = ("A  wire lamp, diode lamp", "B  paper cup, porcelain cup", "C  bus, car", "D  bottle that comes back, carton")
    for k, t in enumerate(rows):
        y = 6.0 - 1.35 * k
        c.segment((0.4, y + 0.68), (13.1, y + 0.68), color="light", width=0.8)
        words(c, 0.5, y, t, pos="right")
        c.segment((7.2, y - 0.25), (12.9, y - 0.25), color=GREY, width=0.9, dash="dashed")
    c.segment((6.8, 0.8), (6.8, 7.3), color="light", width=0.8)
