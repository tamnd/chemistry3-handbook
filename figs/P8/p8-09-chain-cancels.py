"""P8, Chapter 9: the three limits against the length of the tail, and the number of tails in a full ball."""

from _p8_09 import EDGE, FULL, HEAD, REPEL, SEAT, curve, figure, filled, length, mark, page, plot, says, volume, words


@figure("p8-09-chain-cancels", size=(FULL, 2.85), kind="graph",
        alt="Left: the smallest head area for a ball, a rod and a sheet against the number of carbons from 8 to 18. Three level lines at 0.63, "
            "0.42 and 0.21 square nanometres. Right: the number of molecules in a full ball rises from 27 at 8 carbons over 56 at "
            "12 and 94 at 16 to 117 at 18.")
def cancels(c):
    page(c, FULL, 2.85)
    at = plot(c, (1.2, 1.3, 6.2, 5.6), (8, 18), (0, 0.8), (8, 12, 16), (0, 0.2, 0.4, 0.6), "carbons in the tail", "smallest head area, nm²", grid=True)
    for k, t, ink in ((3, "ball", HEAD), (2, "rod", SEAT), (1, "sheet", EDGE)):
        f = lambda n, k=k: k * volume(n) / length(n)  # noqa: E731
        curve(c, at, f, 8, 18, ink, 2.0)
        for n in (8, 12, 16):
            mark(c, at(n, f(n)), ink)
        words(c, at(17, 0)[0], at(8, f(17))[1] + 0.27, t, colour=ink)
    at = plot(c, (8.1, 1.3, 12.8, 5.6), (8, 18), (0, 125), (8, 12, 16), (0, 25, 50, 75, 100), "carbons in the tail", "tails in a full ball", grid=True)
    curve(c, at, filled, 8, 18, REPEL, 2.0)
    for n, v, dx in ((8, 27, 0.15), (12, 56, 0.15), (16, 94, 0.15)):
        assert round(filled(n)) == v
        mark(c, at(n, filled(n)), REPEL)
        words(c, at(n, 0)[0] + dx, at(8, filled(n))[1] - 0.24, str(v), pos="right")
    words(c, 3.7, 6.85, "the shape: no change")
    words(c, 10.45, 6.85, "the size: a steep rise")
    says(c, 13.2, 0.2, "computed")
