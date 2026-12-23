"""A2, Chapter 11, fig:noe-not-mixture. Two CH3 lines of one molecule, and two CH3 lines of two molecules, 3 to 1."""

from _a2_11 import FULL, PROTON, Signal, comb, figure, frames, page, words

D, DD, S = ((8.0, 1),), ((8.0, 1), (2.0, 1)), ((2.0, 1),)
RING = ((7.08, D), (6.80, DD), (6.62, S))
OTHER = ((6.98, D), (6.71, DD), (6.55, S))


@figure("a2-11-not-a-mixture", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two frames, each with the ring region and the CH3 region of a computed spectrum. Left, one substance: three signals on the ring "
            "and two CH3 lines at 2.24 and 2.20 with equal heights, 3H each. Right, a mixture: six signals on the ring, three large and "
            "three small ones, and two CH3 lines with the heights 3 to 1.")
def both(c):
    page(c, FULL, 3.0)
    one = [Signal(v, 1, j) for v, j in RING]
    two = [Signal(v, 0.75, j) for v, j in RING] + [Signal(v, 0.25, j) for v, j in OTHER]
    for (_, a, b), ring, methyl, foot, areas in zip(
            frames(c, ("one substance", "two substances, 3 to 1"), 6.8), (one, two), ((3, 3), (2.25, 0.75)),
            ("each ring signal once", "each ring signal twice"), (("3.0", "3.0"), ("3.0", "1.0")), strict=True):
        comb(c, (a + 0.2, a + 3.9, 2.0, 5.9), ring, 7.2, 6.45, (7.0, 6.8, 6.6), axis="shift in ppm")
        s = comb(c, (a + 4.2, b - 0.2, 2.0, 5.9), (Signal(2.24, methyl[0]), Signal(2.20, methyl[1])), 2.28, 2.16, (2.24, 2.20), axis="")
        for v, t, h in ((2.24, areas[0], 0.9), (2.20, areas[1], 0.9 * methyl[1] / methyl[0])):
            s.name(v, h, t, colour=PROTON)
        words(c, (a + b) / 2, 0.45, foot)
