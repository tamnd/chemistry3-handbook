"""M1, Chapter 4, fig:stg-error-95-is-good. The conversion and the mean length at five moments, as bars."""

from _m1_04 import GREY, ONE, length, page, tint, words

from chb.figlib import FULL, figure

MOMENTS = (0.80, 0.90, 0.95, 0.975, 0.9875)


@figure("m1-04-error-95-is-good", size=(FULL, 2.5), kind="graph",
        alt="Five rows with two bars each. The conversion is 80, 90, 95, 97.5 and 98.75 percent, and these bars look nearly the same. The mean length is 5, 10, 20, 40 and 80 units, and each of these bars has twice the "
            "length of the one before.")
def bars(c):
    page(c, FULL, 2.5)
    words(c, 0.2, 5.95, "conversion", GREY, pos="right")
    words(c, 2.6, 5.95, "mean length", ONE, pos="right")
    for k, p in enumerate(MOMENTS):
        y = 5.1 - 1.05 * k
        x = length(p)
        assert abs(x - 5 * 2 ** k) < 1e-9
        for dy, share, ink, t in ((0.2, p, GREY, rf"{100 * p:g} \%"), (-0.2, x / 80, ONE, f"{x:.0f} units")):
            a, b = 0.3, 0.3 + 10.0 * share
            c.polygon([(a, y + dy - 0.16), (b, y + dy - 0.16), (b, y + dy + 0.16), (a, y + dy + 0.16)], fill=tint(ink, 0.35), color=ink, width=0.6)
            words(c, b + 0.15, y + dy, t, ink, pos="right")
