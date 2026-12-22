"""P2, Chapter 8, fig:pro-half-or-thousand. pH 3 and pH 6 as numbers on a label and as amounts of oxonium."""

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure

LONG = 16.0                                            # the bar of pH 3, in units of the drawing


@figure("p2-08-half-or-thousand", size=(FULL, 1.75), kind="graph",
        alt="Above, two bars for the numbers on the labels: 6 for the shampoo is twice as long as 3 for the cleaner. Below, two bars for the "
            "oxonium: the cleaner has a bar across the page, and the bar of the shampoo is a thousandth of it, as thin as a line.")
def half_or_thousand(c):
    ratio = 10.0 ** -6 / 10.0 ** -3
    assert abs(ratio - 0.001) < 1e-12
    for y, what, bars in ((4.6, "the number", ((3 / 6 * 6.0, "3", ACID), (6.0, "6", BASE))),
                          (0.6, "the oxonium", ((LONG, "", ACID), (LONG * ratio, "", BASE)))):
        for k, (w, words, colour) in enumerate(bars):
            low = y + 1.1 * (1 - k)
            c.polygon([(0, low), (w, low), (w, low + 0.7), (0, low + 0.7)], fill=colour, color=colour, width=0.3)
            c.text((-0.3, low + 0.35), ("cleaner, pH 3", "shampoo, pH 6")[k], pos="left", gap=0)
            c.text((w + 0.3, low + 0.35), words or ("1,000", "1")[k], pos="right", gap=0, color=colour)
        c.text((0, y + 2.15), what, pos="right", gap=0, color="muted")
