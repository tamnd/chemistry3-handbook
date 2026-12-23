"""S13, Chapter 4, fig:iso-hundred-atoms. One hundred atoms of chlorine, sorted, and their masses added up."""

from _s13 import page
from _s13_04 import HEAVY, LIGHT, M_CL, MEAN

from chb.figlib import FULL, figure, tint

N = (76, 24)
SUMS = [n * m for n, m in zip(N, M_CL, strict=True)]
assert [f"{s:.1f}" for s in SUMS] == ["2657.7", "887.3"] and f"{sum(SUMS):.1f}" == "3545.0" and f"{sum(SUMS) / 100:.2f}" == "35.45"


@figure("s13-04-hundred-atoms", size=(FULL, 2.35), kind="particles",
        alt="One hundred balls in two heaps. The 76 light ones have 34.97 u each, together 2657.7 u. The 24 heavy ones have 36.97 u each, "
            "together 887.3 u. All hundred have 3545.0 u, and a hundredth of it is 35.45 u.")
def hundred(c):
    page(c, FULL, 2.35)
    s = 0.4
    for x, n, ink, m, total, words in ((0.6, N[0], LIGHT, M_CL[0], SUMS[0], "76 light"), (0.6 + 21 * s + 0.6, N[1], HEAVY, M_CL[1], SUMS[1], "24 heavy")):
        cols = 19 if n == 76 else 6
        for k in range(n):
            c.circle((x + (k % cols + 0.5) * s, 3.3 + (k // cols + 0.5) * s), 0.17, color=ink, width=0.6, fill=tint(ink, 0.6 if n == 76 else 0.3))
        mid = x + cols * s / 2
        c.text((mid, 5.4), words, pos="center", color=ink)
        c.label((mid, 2.75), rf"{n} \times {m} = {total:.1f}", pos="center", color=ink)
    c.segment((0.6, 2.25), (12.0, 2.25), color="ink", width=0.8)
    c.label((6.4, 1.75), r"2657.7 + 887.3 = 3545.0\ \text{u for all hundred}", pos="center")
    c.label((6.4, 0.85), r"3545.0 / 100 = 35.45\ \text{u for one, in the mean}", pos="center", color=MEAN)
