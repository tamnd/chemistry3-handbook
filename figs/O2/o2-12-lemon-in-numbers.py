"""O2, Chapter 12, fig:amn-lemon-numbers. One free molecule among 630 at pH 7.0, and one in 31,700 such fields at pH 2.5."""

from _o2_12 import LEMON, PAIR, PARTNER, PROTON, WATER, free, lines, page, panel, slice_of, tint, words

from chb.figlib import FULL, figure

H = 2.7
ACROSS, UP = 35, 18


def field(c, x, y, step, one=None):
    """35 by 18 molecules with the lower left one at (x, y). The molecule number one is free."""
    for j in range(UP):
        for i in range(ACROSS):
            if (i, j) != one:
                c.circle((x + step * i, y + step * j), 0.052, n=8, color=None, fill=tint(PROTON, 0.45))
    if one:
        c.circle((x + step * one[0], y + step * one[1]), 0.12, n=30, color=None, fill=PAIR)


@figure("o2-12-lemon-in-numbers", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left, pH 7.0: a field of 630 dots, and one of them is violet for a free molecule that leaves with an arrow. Right, pH 2.5: a field of the same size in which every dot is an ion. Words say that "
            "31,700 such fields have one free molecule.")
def lemon(c):
    page(c, FULL, H)
    assert round(1 / float(free(PARTNER["trimethylamine"], 7.0))) == 633
    assert abs(1 / float(free(PARTNER["trimethylamine"], 2.5)) / 630 - 31700) < 100
    for k, (x0, x1) in enumerate(((0.1, 6.45), (6.75, 13.3))):
        panel(c, x0, 1.55, x1, 5.45, LEMON if k else WATER, 0.94)
        field(c, x0 + 0.33 + 0.05 * k, 1.85, 0.172, None if k else (22, 17))
    words(c, 3.25, 6.25, "pH 7.0", WATER)
    words(c, 9.9, 6.25, "pH 2.5", LEMON)
    slice_of(c, 11.4, 6.25, 0.38)
    c.path([(4.21, 5.0), (4.21, 5.95)], color=PAIR, width=1.5, arrow="->")
    words(c, 4.45, 5.85, "smell", PAIR, pos="right")
    lines(c, 3.25, 0.75, ("630 molecules,", "one of them is free"), "ink")
    lines(c, 10.0, 0.75, ("31,700 fields like this one", "have one free molecule"), "ink")
