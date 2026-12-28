"""M3, Chapter 4, section 2. Two measured curves without names, for a check question and a problem."""

# names
from _m3 import CRACK, PULL, dot, line, page, plot, says, words
from _m3_04 import bars, kind

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("m3-04-check-read-the-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves of stress in megapascals against strain in percent on a grid. Curve a climbs steeply to about 250, bends, reaches 333 near 22 percent and ends at 37 percent. Curve b climbs steeply to about 270, bends, reaches 311 near 10 percent and ends at 13 percent. No name of a metal is given.")
def read(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.8, 6.0), (0, 40), (0, 400), (0, 5, 10, 15, 20, 25, 30, 35, 40), (0, 100, 200, 300, 400), "strain in percent", "stress in MPa", grid=True)
    for name, colour, word, where in (("brass-2", PULL, "a", (30, 350)), ("aluminium-1", CRACK, "b", (13.9, 285))):
        p = bars()[name]
        line(c, at, [(100 * e, s) for e, s in p], colour=colour)
        dot(c, *at(100 * p[-1][0], p[-1][1]), colour=colour)
        words(c, *at(*where), rf"\textbf{{{word}}}", colour=colour)
    says(c, 13.35, 0.2, "measured")
