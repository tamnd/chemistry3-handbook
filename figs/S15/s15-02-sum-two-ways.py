"""S15, Chapter 2, fig:doz-sum-two-ways. The same sum with a dozen and with a mole, in both directions."""

from _s15 import COUNTS, MARK, box, page
from _s15_02 import N_A, arrow_words, sci

from chb.figlib import FULL, figure

assert 3 * 12 == 36 and sci(0.25 * N_A) == r"1.51 \times 10^{23}"


@figure("s15-02-sum-two-ways", size=(FULL, 2.0), kind="drawing",
        alt="Two rows. In the first row 3 dozen eggs on the left and 36 eggs on the right: times 12 to the right, divided by 12 to the left. In the second row 0.25 mol of molecules on the left and "
            "1.51 times ten to the 23 molecules on the right: times 6.02 times ten to the 23 to the right, and divided by it to the left.")
def both(c):
    page(c, FULL, 2.0)
    for y, left, right, f, colour in ((3.9, "3 dozen eggs", r"36\ \text{eggs}", "12", "#6B7280"),
                                      (1.45, "0.25 mol of molecules", sci(0.25 * N_A) + r"\ \text{molecules}", sci(N_A), COUNTS)):
        a = box(c, 2.15, y, 4.0, 1.1, left, colour=colour)
        b = box(c, 11.1, y, 4.4, 1.1, right, colour=colour, math_label=True)
        p, q = a[0] + 2.1, b[0] - 2.3
        arrow_words(c, (p, y + 0.22), (q, y + 0.22), over=r"\times\ " + f, colour=MARK)
        arrow_words(c, (q, y - 0.22), (p, y - 0.22), under=r"\text{divided by}\ " + f, colour=MARK)
