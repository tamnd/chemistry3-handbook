"""T6, Chapter 10, section 1. The drop and the rate, for one choice of the surface."""

# names
from _t6 import GREY, curve, mark, page, plot, says, words
from _t6_10 import FILM, REACT, solid, step, water

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-10-slide-the-surface", size=(FULL, H), kind="graph",
        alt="Two graphs. On the left the drop over the film for a surface that is twice as fast as the film: the line falls to one third. On the right the rate against k s in units of k m. The curve starts as a straight line and bends towards a level at 1, the most that the film can bring. A square marks the point 2 and 0.67.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.5, 5.2, 6.4), (-0.6, 1.0), (0, 1.1), (), (0, 0.5, 1.0), "", "concentration")
    x0, y0 = at(0, 0)
    x1, y1 = at(1, 1.1)
    water(c, x0, y0, x1, y1, share=0.85, colour=GREY)
    solid(c, x1, y0, x1 + 0.45, y1)
    step(c, at, 1, 1 / 3)
    mark(c, *at(1, 1 / 3), REACT, r=0.1)
    words(c, 3.6, 1.15, "film", colour="mutedtext")
    at = plot(c, (7.6, 1.5, 12.9, 6.4), (0, 10), (0, 1.1), (0, 2, 4, 6, 8, 10), (0, 0.5, 1.0), "surface: k_s over k_m".replace("k_s", "$k_\\mathrm{s}$").replace("k_m", "$k_\\mathrm{m}$"), "rate, film = 1")
    c.segment(at(0, 1), at(10, 1), color=FILM, width=1.4, dash="dashed")
    curve(c, at, lambda x: x, 0, 1.08, colour=REACT, width=1.2, dash="dashed")
    curve(c, at, lambda x: x / (1 + x), 0, 10, colour=REACT, width=2.4)
    mark(c, *at(2, 2 / 3), REACT, r=0.1)
    words(c, *at(6.4, 1.06), "the most that the film brings", colour="mutedtext")
    words(c, *at(5.6, 0.62), "the surface has", colour="mutedtext", pos="right")
    words(c, *at(5.6, 0.54), "less and less to say", colour="mutedtext", pos="right")
    says(c, 13.35, 0.35, "computed")
