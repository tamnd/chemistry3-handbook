"""S13, Chapter 4, fig:iso-problem-two-leads. A problem: two samples of lead, one with the mean 207.2 and one with 206.4.

Sample 1 has the shares of the table for S13. Sample 2 is made for the problem: sample 1 with more lead-206, until the mean is 206.4."""

from _s13 import page
from _s13_04 import ISO, bars, mean

from chb.figlib import FULL, figure

M = [m for _, m, _ in ISO["Pb"]]
ONE = [s for *_, s in ISO["Pb"]]
MORE = (mean("Pb") - 206.4) / (mean("Pb") - M[1])
TWO = [round((1 - MORE) * s + (100 * MORE if k == 1 else 0)) for k, s in enumerate(ONE)]
assert TWO == [0, 74, 8, 18] and f"{sum(m * s for m, s in zip(M, TWO, strict=True)) / 100:.1f}" == "206.4"


@figure("s13-04-problem-two-leads", size=(FULL, 2.3), kind="graph",
        alt="Two mass spectra of lead. Sample 1 has bars of 1, 24, 22 and 52 percent at 204, 206, 207 and 208 u. Sample 2 has bars of 0, 74, 8 and 18 percent.")
def leads(c):
    page(c, FULL, 2.3)
    for x, shares, words in ((0.9, ONE, "sample 1"), (7.4, TWO, "sample 2")):
        bars(c, "Pb", (x, 1.3, x + 5.4, 4.9), 203, 209, (204, 206, 207, 208), full=80, shares=shares, w=0.5, name=False, fixed=0)
        c.text((x + 2.7, 0.35), words, pos="center")
