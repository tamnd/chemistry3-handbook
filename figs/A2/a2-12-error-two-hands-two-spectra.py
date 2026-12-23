"""A2, Chapter 12, fig:hnd-error-two. A mixture of the two carvones: the wrong idea with twenty lines, and the ten lines that it has."""

from _a2_12 import CARBON, FULL, OTHER, WRONG, Sheet, carbon_lines, cross, figure, hook, page, words

LINES = carbon_lines()
SHIFTED = (-5.5, 4.0, -4.6, -4.8, -5.2, 5.0, -4.2, -4.4, 4.2, -5.0)               # an invented second set


@figure("a2-12-error-two-hands-two-spectra", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two carbon spectra of a mixture of both carvones. The upper one has twenty lines in two colours, one full and one broken, and a large cross. The lower one has ten lines and "
            "a check mark.")
def error(c):
    page(c, FULL, 3.0)
    top = Sheet(c, (0.3, 11.6, 4.6, 6.4), 210, 0, None, (), "", CARBON, mark=False)
    low = Sheet(c, (0.3, 11.6, 1.45, 3.2), 210, 0, None, (200, 150, 100, 50, 0), "shift of the carbon in ppm", CARBON, mark=False)
    for v, d in zip(LINES, SHIFTED, strict=True):
        top.bar(v, 1.0, width=1.5)
        top.bar(v + d, 1.0, OTHER, width=1.5, dash="dashed")
        low.bar(v, 1.0, width=1.5)
    words(c, low.x(42.7), 3.42, "2 lines", CARBON)
    cross(c, 12.5, 5.5, 0.45, WRONG, 2.6)
    hook(c, 12.5, 2.4, 0.45, width=2.6)
    words(c, 5.95, 7.0, "the wrong idea: a second set of lines", WRONG)
    words(c, 5.95, 3.8, "what the mixture has: ten lines", CARBON)
