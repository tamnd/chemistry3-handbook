"""M1, Chapter 8, fig:cei-problem-tubes. Twenty units in a closed tube at 25 degrees; the tubes at 60 and 100 are empty."""

from _m1_08 import FULL, W, figure, free, left, page, strand, words

FREE = round(20 * left(25, -36.8, -107.0))
assert FREE == 3


@figure("m1-08-problem-bottle-above-the-ceiling", size=(FULL, 2.1), kind="particles",
        alt="Three closed tubes at 25, 60 and 100 degrees Celsius. The first holds two chains with 17 units together and three free monomers. The two others are empty.")
def f(c):
    page(c, FULL, 2.1)
    for k, t in enumerate((25, 60, 100)):
        x0 = 0.35 + k * W / 3
        x1, y0, y1 = x0 + 3.75, 0.95, 4.75
        c.rounded_rect(x0, y0, x1, y1, 0.5, color="#0369A1", width=1.5)
        words(c, (x0 + x1) / 2, 5.05, f"{t} °C")
        words(c, (x0 + x1) / 2, 0.45, "3 of 20 are free" if k == 0 else "20 units: for you", "mutedtext")
        if k == 0:
            strand(c, [(x0 + 0.5 + 0.29 * j, 3.55 + (0.13 if j % 2 else 0)) for j in range(9)], "x*", 0.11)
            strand(c, [(x0 + 0.65 + 0.29 * j, 1.95 + (0.13 if j % 2 else 0)) for j in range(8)], "x*", 0.11)
            for p in ((0.8, 2.75), (3.3, 2.5), (2.3, 4.25)):
                free(c, (x0 + p[0], p[1]), 0.11)
