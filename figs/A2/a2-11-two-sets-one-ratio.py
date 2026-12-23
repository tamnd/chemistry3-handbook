"""A2, Chapter 11, fig:noe-two-sets. Three windows of a mixture 80 to 20: the areas of each pair have one ratio."""

from _a2_11 import FULL, PROTON, Signal, comb, figure, frames, page

LARGE, SMALL = 0.8, 0.2
WINDOWS = (("CH, 1H", 1, ((6.9, 6),), 2.816, 3.20, 3.32, 2.70, (3.2, 3.0, 2.8)),
           (r"CH$_3$ on the ring, 3H", 3, (), 2.210, 2.28, 2.32, 2.17, (2.3, 2.25, 2.2)),
           (r"two CH$_3$, 6H", 6, ((6.9, 1),), 1.216, 1.26, 1.31, 1.17, (1.3, 1.25, 1.2)))


@figure("a2-11-two-sets-one-ratio", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Three windows of one computed spectrum. The CH group: a small septet at 3.20 with the area 0.20 and a large one at 2.82 with "
            "0.80. The CH3 group on the ring: a small line at 2.28 with 0.60 and a large one at 2.21 with 2.40. The two CH3 groups: a "
            "small doublet at 1.26 with 1.20 and a large one at 1.22 with 4.80.")
def windows(c):
    page(c, FULL, 2.6)
    for (title, n, split, big, small, left, right, ticks), (_, a, b) in zip(WINDOWS, frames(c, [w[0] for w in WINDOWS], 5.8), strict=True):
        s = comb(c, (a + 0.25, b - 0.25, 1.25, 5.3), (Signal(small, SMALL * n, split), Signal(big, LARGE * n, split)), left, right, ticks,
                 axis="shift in ppm")
        s.name(small, 0.32, f"{SMALL * n:.2f}", colour=PROTON)
        s.name(big, 0.9, f"{LARGE * n:.2f}", colour=PROTON)
