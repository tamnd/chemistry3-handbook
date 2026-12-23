"""A2, Chapter 4, fig:frg-two-ketones. Single peaks of two ketones with the formula C5H10O."""

from _a2_04 import FULL, SINGLE, figure, mass, page, words


@figure("a2-04-problem-two-ketones", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Two mass spectra side by side. A has bars at 29 with 59, 57 with 100 and 86 with 21. B has bars at 43 with 100, 71 with 6 and 86 with 21.")
def ketones(c):
    page(c, FULL, 2.3)
    for x0, who, name in ((0.3, "A", "pentan-3-one"), (7.05, "B", "3-methylbutan-2-one")):
        peaks = SINGLE[name]
        mass(c, (x0, x0 + 6.0, 1.1, 4.4), peaks, 24, 92, range(30, 91, 10), names={m: f"{m} ({h})" for m, h in peaks}, mark=False)
        words(c, x0 + 5.6, 5.1, who, size="large")
