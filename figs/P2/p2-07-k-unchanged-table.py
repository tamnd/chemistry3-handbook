"""P2, Chapter 7, fig:cat-k-unchanged-table. Three cases for hydrogen iodide at 700 K; the third one cannot be."""

from _p2_07 import K_HI, KB, KF, MARK, PEROXIDE, RED

from chb.figlib import WIDE, figure

ROWS = (("no catalyst", "0.0321", "0.000579", "55", PEROXIDE), ("both 1000 times faster", "32.1", "0.579", "55", MARK),
        ("only the way there faster", "32.1", "0.000579", "55,000", RED))
assert abs(KF - 0.0321) < 1e-4 and abs(KB - 0.000579) < 1e-6
assert [round(f / b, -3 if f / b > 1000 else 0) for f, b in ((KF, KB), (1000 * KF, 1000 * KB), (1000 * KF, KB))] == [55, 55, 55000] or round(K_HI) in (55, 56)


@figure("p2-07-k-unchanged-table", size=(WIDE, 1.9), kind="drawing",
        alt="A table with three rows and the columns k forward, k backward and K. No catalyst: 0.0321, 0.000579, K 55. Both a "
            "thousand times faster: 32.1, 0.579, K 55. Only the way there faster: 32.1, 0.000579, K 55,000; this row has "
            "a red cross.")
def k_unchanged_table(c):
    xs = (0, 5.4, 7.3, 9.2)
    c.label((xs[1], 0), r"k_\mathrm{f}", pos="center")
    c.label((xs[2], 0), r"k_\mathrm{r}", pos="center")
    c.label((xs[3], 0), r"K = k_\mathrm{f}/k_\mathrm{r}", pos="center")
    c.segment((-0.1, -0.45), (11.3, -0.45), width=0.8)
    for i, (words, kf, kb, k, colour) in enumerate(ROWS):
        y = -1.05 - 0.95 * i
        c.text((xs[0], y), words, pos="right", color=colour, gap=0)
        for x, t in zip(xs[1:], (kf, kb, k), strict=True):
            c.text((x, y), t, color=colour)
    for s in (-1, 1):
        c.segment((10.65, y - 0.22 * s), (11.09, y + 0.22 * s), color=RED, width=1.4)
