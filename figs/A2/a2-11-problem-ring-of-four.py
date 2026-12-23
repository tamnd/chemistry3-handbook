"""A2, Chapter 11, fig:noe-ring-of-four. The two ring signals of four different groups on a ring, for three patterns."""

from _a2_11 import FULL, Signal, comb, figure, frames, page

CASES = (("X", ((8.0, 1),)), ("Y", ((2.0, 1),)), ("Z", ()))


@figure("a2-11-problem-ring-of-four", size=(FULL, 2.1), aspect="auto", kind="spectrum",
        alt="Three computed spectra X, Y and Z from 7.15 to 6.65 ppm with two signals each, at 7.00 and 6.80. In X both are doublets of 8 Hz, "
            "in Y both are doublets of 2 Hz, and in Z both are single lines.")
def cases(c):
    page(c, FULL, 2.1)
    for (_, split), (_, a, b) in zip(CASES, frames(c, [t[0] for t in CASES], 4.55), strict=True):
        comb(c, (a + 0.3, b - 0.3, 1.25, 4.1), (Signal(7.00, 1, split), Signal(6.80, 1, split)), 7.15, 6.65, (7.1, 6.9, 6.7), axis="shift in ppm")
