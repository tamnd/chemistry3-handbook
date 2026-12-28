"""T4, Chapter 2, fig:fed-problem-two-trees. The ethene of two invented countries."""

from _t4_02 import FULL, GREY, MASS, band, figure, page, says, split, words


@figure("t4-02-problem-two-trees", size=(FULL, 2.6), kind="drawing",
        alt="Two trees of invented countries. North has 20 million tonnes: polyethylene 12, PVC 4, polyester 2, everything else 2. South has 5 million tonnes: polyethylene 1, PVC 3, polyester 0.5, everything else 0.5.")
def views(c):
    page(c, FULL, 2.6)
    for x, name, whole, parts, ys in ((0.2, "North", 20, (12, 4, 2, 2), (4.45, 2.6, 1.55, 0.7)), (7.0, "South", 5, (1, 3, 0.5, 0.5), (4.0, 3.05, 2.1, 1.3))):
        s = 0.16
        band(c, (x, 3.0), (x + 1.6, 3.0), s * whole, k=0.4)
        words(c, x + 0.8, 3.0 if whole > 9 else 3.95, [name, str(whole)], colour="#FFFFFF" if whole > 9 else "ink")
        split(c, x + 1.6, 3.0, s, parts, x + 3.5, ys, colours=[MASS, MASS, MASS, GREY], ks=[0.55, 0.55, 0.55, 0.8])
        for m, y, what in zip(parts, ys, ("polyethylene", "PVC", "polyester", "everything else"), strict=True):
            words(c, x + 3.65, y, f"{what} {m}", pos="right")
    says(c, 13.4, 6.2, "invented numbers, million tonnes of ethene")
