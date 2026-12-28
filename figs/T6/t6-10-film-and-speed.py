"""T6, Chapter 10, section 2. The thickness of the film against the speed."""

# names
from _t6 import GREY, curve, mark, page, plot, says, words
from _t6_10 import D_WATER, FILM, bead, film_water, water

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-10-film-and-speed", size=(FULL, H), kind="graph",
        alt="The thickness of the film at a bead of 4 millimetres against the speed of the water from 0 to 0.5 metre in a second. The curve falls steeply at first and then slowly. Squares mark 0.10 metre in a second with 0.033 millimetre and 0.40 with 0.017 millimetre.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.5, 12.4, 7.0), (0, 0.5), (0, 0.16), (0, 0.1, 0.2, 0.3, 0.4, 0.5), (0, 0.05, 0.10, 0.15), "speed of the water, m/s", "thickness of the film, mm", ytick=lambda v: f"{v:.2f}")


    def thick(u):
        return 1000 * D_WATER / film_water(0.004, u)


    curve(c, at, thick, 0.0042, 0.5, colour=FILM, width=2.6, n=400)
    for u in (0.1, 0.4):
        mark(c, *at(u, thick(u)), FILM, r=0.1)
        c.segment(at(u, 0), at(u, thick(u)), color=GREY, width=0.8, dash="dotted")
    words(c, *at(0.108, 0.046), "0.033 mm", pos="right")
    words(c, *at(0.40, 0.031), "0.017 mm")
    words(c, *at(0.045, 0.125), ["without flow it is 2 mm,", "far above this page"], pos="right", colour="mutedtext")
    words(c, *at(0.25, 0.066), "four times the speed, half the film", pos="right", colour="mutedtext")
    says(c, 13.35, 0.35, "computed for a bead of 4 mm")
