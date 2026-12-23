"""A2, Chapter 4, fig:frg-ester-or-not. Single peaks of two bottles with the formula C4H8O2."""

from _a2_04 import FULL, SINGLE, figure, mass, page, words


@figure("a2-04-problem-ester-or-not", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Two mass spectra side by side. X has bars at 29 with 100, 57 with 84, 59 with 31 and 88 with 50. Y has bars at 43 with 56, 45 with 100 and 88 with 10.")
def bottles(c):
    page(c, FULL, 2.3)
    for x0, who, name in ((0.3, "X", "methyl propanoate"), (7.05, "Y", "3-hydroxybutan-2-one")):
        peaks = SINGLE[name]
        s = mass(c, (x0, x0 + 6.0, 1.1, 4.3), peaks, 24, 94, range(30, 91, 10), mark=False)
        for m, h in peaks:
            s.name(m, h / 100, f"{m} ({h})", dx={57: -0.3, 59: 0.5, 43: -0.45, 45: 0.2}.get(m, 0))
        words(c, x0 + 5.6, 5.1, who, size="large")
