"""M3, Chapter 4, section 2. The whole curve of one bar of steel, and its first percent."""

# names
from _m3 import CRACK, PULL, dot, line, page, plot, rect, says, words
from _m3_04 import TINTS, bars, kind, thin

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.1


@figure("m3-04-real-curve-of-steel", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of stress in megapascals against strain in percent for the second bar of steel 4130. Left the whole test: the curve jumps up to 365, climbs slowly to 486 at a strain of 15 percent, falls and ends at 361 at 36 percent. A narrow frame at the left edge marks the first percent. Right the first percent alone: the points rise on a straight line to about 300, then the curve bends over to 394.")
def real(c):
    page(c, FULL, H)
    p = bars()["steel-4130-2"]
    at = plot(c, (1.5, 1.35, 7.9, 6.6), (0, 40), (0, 500), (0, 10, 20, 30, 40), (0, 100, 200, 300, 400, 500), "strain in percent", "stress in MPa")
    line(c, at, [(100 * e, s) for e, s in p])
    (a, b), (d, e) = at(0, 0), at(1, 500)
    rect(c, a, b, d, e, colour=PULL, width=1.2, fill=tint(PULL, 0.85), layer=FILL)
    dot(c, *at(100 * p[-1][0], p[-1][1]), colour=CRACK)
    words(c, *at(35.6, 320), "in two", pos="below left", gap=1)
    words(c, *at(14.7, 445), "the largest stress")
    words(c, *at(4, 210), ["the first", "percent"], pos="right", colour=PULL, line=0.38)
    at = plot(c, (9.0, 1.35, 13.0, 6.6), (0, 1), (0, 500), (0, 0.5, 1), (0, 100, 200, 300, 400, 500), "strain in percent", "stress in MPa")
    rect(c, 9.0, 1.35, 13.0, 6.6, colour=PULL, width=1.0, layer=FILL)
    for e, s in thin(p, 0.0002, 0.01):
        dot(c, *at(100 * e, s), colour=TINTS["steel-4130"], r=0.06)
    words(c, *at(0.22, 130), ["straight,", "as a spring"], pos="right", line=0.38)
    words(c, *at(0.5, 320), "it bends over", pos="right")
    says(c, 13.35, 0.2, "measured")
