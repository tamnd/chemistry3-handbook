"""T6, Chapter 10, section 1. The drop over the film for three surfaces."""

# names
from _t6 import A, GREY, mark, page, plot, says, words
from _t6_10 import REACT, solid, water

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-10-drop-over-the-film", size=(FULL, H), kind="graph",
        alt="The concentration against the place, from the stream at the left through the still film to the surface at the right. Three lines start at the same height. For a slow surface the line falls to 0.91, for an equal one to 0.50 and for a fast one to 0.09.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.5, 9.4, 7.0), (-0.6, 1.0), (0, 1.1), (), (0, 0.5, 1.0), "", "concentration, stream = 1")
    x0, y0 = at(0, 0)
    x1, y1 = at(1, 1.1)
    water(c, x0, y0, x1, y1, share=0.85, colour=GREY)
    solid(c, x1, y0, x1 + 0.7, y1)
    for k, (ks, name) in enumerate(((0.1, ["slow surface", "0.91 is left"]), (1.0, ["film and surface equal", "0.50 is left"]), (10.0, ["fast surface", "0.09 is left"]))):
        low = 1 / (1 + ks)
        c.path([at(0, 1), at(1, low)], color=REACT, width=1.6 + 0.5 * k)
        mark(c, *at(1, low), REACT)
        words(c, x1 + 0.95, at(1, low)[1], name, pos="right")
    c.path([at(-0.6, 1), at(0, 1)], color=A, width=2.6)
    words(c, (1.5 + x0) / 2, 1.18, "stream")
    words(c, (x0 + x1) / 2, 1.18, "still film")
    words(c, x1 + 0.35, 1.18, "solid")
    says(c, 13.35, 0.4, "computed")
