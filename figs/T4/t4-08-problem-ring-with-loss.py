"""T4, Chapter 8: the ring of chlorine with a loss of three percent"""

from _t4_08 import arrow, band, CHLORINE_INK, GONE, GREY, page, panel, says, TITAN_INK, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-problem-ring-with-loss", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes with a ring of chlorine between them. From the right box comes 200,000 tonnes of white pigment a year. In the ring stands a question mark for the chlorine that goes round. Three percent of it leaves at the bottom with a bar, and a second question mark stands at the new chlorine that comes in.")
def f(c):
    page(c, FULL, H)
    panel(c, 3.6, 2.5, 5.6, 5.6, GREY)
    panel(c, 8.4, 2.5, 10.4, 5.6, GREY)
    words(c, 4.6, 4.05, ["ore meets", "chlorine"])
    words(c, 9.4, 4.05, ["vapour", "meets", "oxygen"])
    arrow(c, [(5.6, 5.0), (8.4, 5.0)], colour=TITAN_INK, width=2.2)
    words(c, 7.0, 5.4, "vapour", colour=TITAN_INK)
    arrow(c, [(8.4, 3.1), (5.6, 3.1)], "round", width=2.2)
    words(c, 7.0, 4.0, ["goes round:", r"\large ?"], colour=CHLORINE_INK)
    arrow(c, [(1.9, 5.0), (3.6, 5.0)], colour=TITAN_INK, width=2.0)
    words(c, 1.75, 5.0, "ore", pos="left", colour=TITAN_INK)
    arrow(c, [(1.9, 3.1), (3.6, 3.1)], colour=CHLORINE_INK, width=1.4)
    words(c, 1.75, 3.1, ["new", "chlorine: ?"], pos="left", colour=CHLORINE_INK)
    arrow(c, [(4.6, 2.5), (4.6, 1.4)], "gone", width=1.4)
    words(c, 4.85, 1.85, "3 percent of the chlorine leaves", pos="right", colour=GONE)
    arrow(c, [(10.4, 4.05), (11.6, 4.05)], colour=TITAN_INK, width=2.2)
    words(c, 11.7, 4.05, ["200,000 t", "a year"], pos="right", colour=TITAN_INK)
    says(c, 13.3, 0.4, "invented")
