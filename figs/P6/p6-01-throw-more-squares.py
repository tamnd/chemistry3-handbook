"""P6, Chapter 1, fig:thr-throw-more-squares. The chance of each share of marks for four sizes of the throw; the band from 45 to 55 percent is shaded."""

from _p6_01 import BACK, FACTOR, FILL, FULL, MANY, SMALL, chance, page, pl, rect, words

from chb.figlib import figure


@figure("p6-01-throw-more-squares", size=(FULL, 2.3), kind="graph",
        alt="Four graphs of the chance over the share of marks, for 10, 40, 200 and 1000 squares. The hill gets "
            "narrower from picture to picture. The part between 45 and 55 percent holds 25, 57, 86 and 99.9 "
            "percent of all throws.")
def f(c):
    page(c, FULL, 2.3)
    for i, n in enumerate((10, 40, 200, 1000)):
        top = 1.12 * chance(n, n // 2)
        f = pl.Frame(c, (0, 100), (0, top), box=(0.25 + 3.4 * i, 1.35, 3.05 + 3.4 * i, 4.6))
        (x0, y0), (x1, y1) = f(45, 0), f(55, top)
        rect(c, x0, y0, x1, y1, color=None, fill=FACTOR, k=0.85, layer=BACK)
        c.segment(f(0, 0), f(103, 0), width=0.9)
        for t in (0, 50, 100):
            c.tick(f(t, 0), (0, 1))
            c.text(f(t, 0), f"{t}", pos="below", size=SMALL, tick=True, gap=2.6)
        for k in range(n + 1):
            h = chance(n, k)
            if h > top / 500:
                w = 100 / n * (0.8 if n < 100 else 1)
                (a, b), (d, e) = f(100 * k / n - w / 2, 0), f(100 * k / n + w / 2, h)
                rect(c, max(a, f(0, 0)[0]), b, min(d, f(100, 0)[0]), e, color=None, fill=MANY, k=0.25, layer=FILL)
        inside = sum(chance(n, k) for k in range(n + 1) if 45 * n <= 100 * k <= 55 * n)
        words(c, 1.65 + 3.4 * i, 5.4, f"{n} squares")
        words(c, 2.0 + 3.4 * i, 4.35, {10: "25 \\%", 40: "57 \\%", 200: "86 \\%", 1000: "99.9 \\%"}[n], pos="right", color=FACTOR)
        assert abs(inside - {10: 0.246, 40: 0.570, 200: 0.863, 1000: 0.9986}[n]) < 0.001, (n, inside)
    words(c, 6.7, 0.35, "share of marks / \\%")
