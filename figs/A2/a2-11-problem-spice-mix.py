"""A2, Chapter 11, fig:noe-spice-mix. Two windows of a computed spectrum of thymol, carvacrol and p-cymene, 2.00 to 0.40 to 0.40."""

from _a2_11 import FULL, PROTON, Signal, comb, figure, page

SEPT = ((6.9, 6),)


@figure("a2-11-problem-spice-mix", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="Two windows of one computed spectrum with the areas. Left: a septet at 3.20 with 2.00, and two septets that overlap between 2.90 "
            "and 2.80 with 0.80 together. Right: three single lines at 2.32 with 1.20, at 2.28 with 6.00 and at 2.21 with 1.20.")
def mix(c):
    page(c, FULL, 2.5)
    s = comb(c, (0.3, 7.6, 1.25, 6.1), (Signal(3.20, 2.0, SEPT), Signal(2.87, 0.4, SEPT), Signal(2.816, 0.4, SEPT)), 3.32, 2.70,
             (3.3, 3.2, 3.1, 3.0, 2.9, 2.8, 2.7))
    s.name(3.20, 0.88, "2.00", colour=PROTON)
    s.name(2.843, 0.27, "0.80", colour=PROTON)
    t = comb(c, (8.2, 13.15, 1.25, 6.1), (Signal(2.32, 1.2), Signal(2.28, 6.0), Signal(2.21, 1.2)), 2.35, 2.17, (2.35, 2.30, 2.25, 2.20), axis="in ppm")
    for v, a, h in ((2.32, "1.20", 0.18), (2.28, "6.00", 0.88), (2.21, "1.20", 0.18)):
        t.name(v, h, a, colour=PROTON)
