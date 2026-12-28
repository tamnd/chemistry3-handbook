"""M3, Chapter 11, Section 11.3. The length of a body without pores against its share of solid at the start."""

# names
from _m3 import CERAMIC, curve, mark, page, plot, rect, says, words

from chb.figlib import FULL, figure, tint
# end

H = 2.7


@figure("m3-11-gel-that-shrinks", size=(FULL, H), kind="graph",
        alt="A graph. The curve begins at zero, climbs steeply and then ever more slowly to 1. A gel with 5 percent has 0.37, a gel with 10 percent 0.46, and a pressed powder with 56 percent 0.82.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.45, 8.9, 5.6), (0, 1), (0, 1), (0, 0.25, 0.5, 0.75, 1), (0, 0.25, 0.5, 0.75, 1), "share of solid at the start", "length at the end, as part of the first length", grid=True)
    curve(c, at, lambda x: x ** (1 / 3), 0, 1, colour=CERAMIC, n=600)
    for x, say, dx, dy in ((0.05, "gel, 0.37", 0.25, -0.12), (0.10, "gel, 0.46", 0.25, -0.12), (0.556, "pressed powder, 0.82", 0.15, -0.35)):
        u, v = at(x, x ** (1 / 3))
        mark(c, u, v, r=0.09)
        words(c, u + dx, v + dy, say, pos="right")
    for k, (x, say) in enumerate(((0.05, "5"), (0.556, "56"))):
        X, big = 9.75 + 1.95 * k, 1.6
        s = big * x ** (1 / 3)
        rect(c, X, 3.2, X + big, 3.2 + big, colour="#94A3B8", width=1.1, dash="dashed", fill=tint(CERAMIC, 0.93))
        rect(c, X, 3.2, X + s, 3.2 + s, colour=CERAMIC, width=1.4, fill="#EAC899")
        words(c, X + big / 2, 2.8, say + r" \% solid")
    words(c, 11.5, 5.35, ["before (dashed)", "and after"])
    says(c, 13.35, 0.3, "computed")
