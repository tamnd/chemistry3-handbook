"""T6, Chapter 10, section 4. Concentration and temperature across the film of a hot grain."""

# names
from _t6 import A, GREY, LINE, MADE, page, says, words
from _t6_10 import grain, solid, water

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-10-grain-with-a-fever", size=(FULL, H), kind="graph",
        alt="Two graphs one above the other in one frame, from the gas through the film into the grain. The violet concentration is level in the gas and falls in the film. The red temperature is level in the gas and rises in the film by the same part.")
def way(c):
    page(c, FULL, H)
    x0, x1, x2, x3 = 1.7, 4.6, 8.0, 11.0
    water(c, x1, 1.4, x2, 6.9, share=0.85, colour=GREY)
    solid(c, x2, 1.4, x3, 6.9, share=0.7)
    c.path([(x0, 7.3), (x0, 1.4), (x3 + 0.4, 1.4)], color=LINE, width=1.4)
    c.path([(x0, 3.6), (x1, 3.6), (x2, 2.1), (x3, 2.1)], color=A, width=2.6)
    c.path([(x0, 4.6), (x1, 4.6), (x2, 6.1), (x3, 6.1)], color=MADE, width=2.6)
    words(c, x0 + 0.15, 5.0, "temperature", pos="right", colour=MADE)
    words(c, x0 + 0.15, 3.2, "concentration", pos="right", colour=A)
    words(c, x3 + 0.2, 6.1, ["temperature", "of the grain"], pos="right", colour=MADE)
    words(c, x3 + 0.2, 2.1, ["concentration", "at the surface"], pos="right", colour=A)
    c.arrow((x1 + 0.4, 1.85), (x2 - 0.9, 1.85), color=A, width=1.5)
    words(c, x1 + 0.4, 2.15, "A goes in", pos="right", colour=A)
    c.arrow((x2 - 0.4, 6.5), (x1 + 0.6, 6.5), color=MADE, width=1.5)
    words(c, x1 + 0.3, 6.15, "heat goes out", pos="right", colour=MADE)
    for x, name in (((x0 + x1) / 2, "gas"), ((x1 + x2) / 2, "still film"), ((x2 + x3) / 2, "grain")):
        words(c, x, 1.0, name)
    says(c, 13.35, 0.35, "model")
