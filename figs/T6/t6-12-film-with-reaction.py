"""T6, Chapter 12, Section 12.3. The gas in the film for four Hatta numbers."""

# names
from _t6 import A, GREY, LINE, curve, page, plot, rect, says, tint, words
from _t6_12 import SKIN, film_curve, liquid

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-12-film-with-reaction", size=(FULL, H), kind="graph",
        alt="The concentration of the gas in the film against the way, for four Hatta numbers, with an empty bulk. For 0.1 it is a straight line from one to zero. For 1 it sags a little, for 3 a lot, and for 10 it falls to zero in the first third of the film.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 12.6, 6.3), (0, 1), (0, 1.0), (0, 0.25, 0.5, 0.75, 1), (0, 0.25, 0.5, 0.75, 1), xlabel="way through the film, as a share of its thickness", ylabel="gas, as a share of the value at the skin", grid=True)
    c.segment(at(0, 0), at(0, 1), color=SKIN, width=2.4)
    for ha, w, dash in ((0.1, 1.6, "solid"), (1, 1.6, "dashed"), (3, 2.0, "solid"), (10, 2.6, "solid")):
        curve(c, at, lambda u, ha=ha: film_curve(u, ha), 0, 1, colour=A, width=w, dash=dash)
    words(c, *at(0.62, 0.43), "Ha = 0.1", pos="right")
    words(c, *at(0.43, 0.455), "1", pos="left")
    words(c, *at(0.36, 0.21), "3", pos="right")
    words(c, *at(0.17, 0.10), "10", pos="left")
    words(c, 1.8, 0.45, "the skin", colour=SKIN)
    says(c, 13.35, 0.2, "model, the bulk is empty")
