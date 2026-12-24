"""I2, Chapter 8, fig:mlo-floor. Twelve electrons of the ligands in the six low levels, and the three of chromium above them."""

from _i2_08 import BETWEEN, FLOOR, ladder, page
from chb.figlib import FULL, figure


@figure("i2-08-ligands-fill-the-lower-floor", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Two ladders. Left: the six low levels a1g, t1u and e g hold twelve electrons in pairs, words: six pairs from six ligands. The levels above are empty. Right: the same with three more electrons, one in "
            "each of the three t2g levels, words: three from chromium(III). The two e g star levels are empty.")
def ligands_fill_the_lower_floor(c):
    page(c, FULL, 2.75)
    for x, n, one, two in ((3.0, 12, "first the ligands", r"$6 \times 2 = 12$ electrons"), (9.8, 15, "then chromium(III)", r"$12 + 3 = 15$ electrons")):
        high = ladder(c, x, 1.5, n, k=1.42, floors=range(5))
        c.text((x, 0.75), r"\strut " + one, gap=0)
        c.text((x, 0.28), r"\strut " + two, gap=0, color="muted")
        c.rounded_rect(x - 1.05, 1.25, x + 1.65, high[2] + 0.42, 0.12, color=FLOOR, width=0.8)
    c.arrow((5.3, 3.6), (7.4, 3.6), color="muted", width=1.2)
    c.text((12.0, 1.5 + 1.42 * 2.1), r"\strut from Cr", pos="right", gap=0, color=BETWEEN)
    c.text((12.0, 2.1), r"\strut from $\mathrm{NH_3}$", pos="right", gap=0, color=FLOOR)
