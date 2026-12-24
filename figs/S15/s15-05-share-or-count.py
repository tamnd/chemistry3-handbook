"""S15, Chapter 5, fig:pct-share-or-count. Two atoms A and one atom B: the bar of numbers and the bar of masses for two pairs of masses.
The still twin of interactive/share-or-count."""

from _s15 import ONE, TWO, page
from _s15_05 import shares_bar, words

from chb.figlib import FULL, figure, tint

A, B = tint(ONE, 0.7), tint(TWO, 0.7)


@figure("s15-05-share-or-count", size=(FULL, 2.75), kind="drawing",
        alt="Two atoms of A and one atom of B in each molecule. Above A has the mass 1 and B the mass 16: by number A has 66.7 percent, by mass 11.1 percent. "
            "Below both have the mass 1: by number and by mass A has 66.7 percent.")
def f(c):
    page(c, FULL, 2.75)
    for y, a, b, name in ((3.9, 1, 16, "A = hydrogen, 1 u, and B = oxygen, 16 u"), (0.3, 1, 1, "A and B equally heavy")):
        words(c, 0.2, y + 2.62, name, pos="right", gap=0)
        m = 2 * a / (2 * a + b)
        words(c, 1.0, y + 1.75, "by number")
        shares_bar(c, 2.3, y + 1.45, 10.8, [(2 / 3, r"A: 66.7\,\%", A), (1 / 3, r"B: 33.3\,\%", B)], h=0.65)
        words(c, 1.0, y + 0.35, "by mass")
        assert f"{100 * m:.1f}" in ("11.1", "66.7")
        shares_bar(c, 2.3, y + 0.05, 10.8, [(m, rf"A: {100 * m:.1f}\,\%", A), (1 - m, rf"B: {100 - 100 * m:.1f}\,\%", B)], h=0.65)
