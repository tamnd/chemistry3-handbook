"""S15, Chapter 8, fig:yld-check-find-the-rest. A balance of mass with one empty place."""

from _s15 import GREY, STRUT, page
from _s15_08 import MADE, OTHER, lying

from chb.figlib import FULL, figure

REST = 20.0 - 16.0 - 2.1 - 0.4
assert f"{REST:.1f}" == "1.5"
K = 0.6                                           # cm on the page for 1 g


@figure("s15-08-check-find-the-rest", size=(FULL, 1.75), kind="graph",
        alt="Two bars of equal length. The promise is 20.0 g. Under it four parts: 16.0 g on the scale, 2.1 g on the spoon and the glass, 0.4 g in the filter paper, and a dashed part with a question mark in the water.")
def f(c):
    page(c, FULL, 1.75)
    lying(c, 0.7, 3.2, 0.8, [(20.0, None, "promised: 20.0 g")], K)
    at = lying(c, 0.7, 1.95, 0.8, [(16.0, MADE, "on the scale: 16.0 g"), (2.1, OTHER, "2.1 g"), (0.4, GREY, ""), (REST, None, "?")], K)
    for a, x, words in ((1, 8.2, ("on spoon and glass", "2.1 g")), (2, 10.75, ("in the paper", "0.4 g")), (3, 12.55, ("in the water", "? g"))):
        c.segment(((at[a] + at[a + 1]) / 2, 1.9), (x, 1.15), color=GREY, width=0.7)
        for k, t in enumerate(words):
            c.text((x, 0.85 - 0.42 * k), STRUT + t)
