"""T4, Chapter 6, a problem. The share of dioxide in the gas of a copper works in one day."""

from _t4_06 import FULL, GREY, MASS, dot, figure, page, plot, says, words

H = 2.6
SHARE = (5, 6, 8, 10, 12, 12, 10, 7, 5, 6, 8, 11, 12, 11, 9, 6, 5, 7, 9, 12, 12, 10, 8, 6, 5)


@figure("t4-06-problem-metal-works", size=(FULL, H), kind="graph",
        alt="A graph of the share of sulfur dioxide in the gas from a copper works in percent over 24 hours. The invented points go up and down three times between 5 and 12 percent, each time in about eight hours.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 12.6, 5.4), (0, 24), (0, 14), range(0, 25, 4), (0, 2, 4, 6, 8, 10, 12, 14), "hour of the day", "sulfur dioxide, percent", grid=True)
    c.path([at(k, v) for k, v in enumerate(SHARE)], color=GREY, width=1.0)
    for k, v in enumerate(SHARE):
        dot(c, *at(k, v), "invented")
    says(c, 13.3, 6.05, "invented")
