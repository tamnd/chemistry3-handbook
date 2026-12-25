"""A3, Chapter 8, fig:ppr-hill. The hills after 5, 20 and 100 steps for the share 0.5."""

from _a3_08 import FIRST, RIGHT, SECOND, hill, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 3.2


@figure("a3-08-row-of-coins", size=(FULL, H), kind="graph",
        alt="Three bar charts of the share of the crowd in each cup, from cup 0 to 60. After 5 steps the hill is at 2.5 and reaches 0.31. After 20 steps it is at "
            "10 and reaches 0.18. After 100 steps it is at 50 and reaches 0.08, and it is much wider.")
def rows(c):
    page(c, FULL, H)
    f = plot(c, (1.5, 1.35, 12.6, 7.0), (-1, 70), (0, 0.35), range(0, 71, 10), (0, 0.1, 0.2, 0.3), "cup", "share of the crowd")
    for n, ink, t in ((5, SECOND, "5 steps"), (20, RIGHT, "20 steps"), (100, FIRST, "100 steps")):
        h = hill(n, 0.5)
        for k, v in enumerate(h):
            if v > 1e-4:
                a, b = spot(f, k - 0.42, 0), spot(f, k + 0.42, v)
                c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(ink, 0.35 if n != 20 else 0.55), color=ink, width=0.4)
        top = spot(f, n / 2 + (1.8 if n == 5 else 0), max(h))
        words(c, top[0] + (0.35 if n == 5 else 0), top[1] + (0 if n == 5 else 0.35), t, ink, "right" if n == 5 else "center")
    p, q = spot(f, 45, 0.108), spot(f, 55, 0.108)
    words(c, (p[0] + q[0]) / 2, p[1] + 0.95, r"middle at 50, $\sigma = 5$", FIRST)
