"""T6, Chapter 10, the summary. What film, pore and reaction listen to."""

# names
from _t6 import A, block, page, rect, says, tint, words
from _t6_10 import FILM, PORE, REACT

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("t6-10-summary-who-is-in-charge", size=(FULL, H), kind="drawing",
        alt="Three blocks in a row, named film, pore and reaction. Under the film stand flow and size, under the pore stands size, and under the reaction stands temperature.")
def way(c):
    page(c, FULL, H)
    c.arrow((0.3, 4.9), (1.35, 4.9), color=A, width=2.0)
    for k, (name, colour, ask) in enumerate((("film", FILM, ["listens to the flow", "and to the size"]), ("pore", PORE, ["listens to the size,", "half to the temperature"]), ("reaction", REACT, ["listens to the", "temperature"]))):
        x = 1.5 + 3.95 * k
        rect(c, x, 4.2, x + 3.5, 5.6, colour=colour, width=1.8, fill=tint(colour, 0.6))
        words(c, x + 1.75, 4.9, name)
        if k:
            c.arrow((x - 0.42, 4.9), (x - 0.04, 4.9), color=A, width=2.0)
        c.arrow((x + 1.75, 3.05), (x + 1.75, 4.1), color=colour, width=1.4)
        words(c, x + 1.75, 2.45, ask)
    words(c, 7.2, 6.15, "the resistances add: the longest block is in charge")
    words(c, 0.8, 5.3, "A", colour=A)
    says(c, 13.35, 0.5, "model")
