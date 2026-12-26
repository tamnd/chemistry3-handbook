"""M1, Chapter 8, fig:cei-stable. Three chains above the ceiling: a living end, two closed ends, and a chain that tore."""

from _m1_08 import FULL, W, figure, free, page, panel, strand, words

TEXT = (("one living end", "it opens"), ("two closed ends", "it stays"), ("torn in the middle", "both pieces open"))


@figure("m1-08-above-the-ceiling-and-stable", size=(FULL, 2.0), kind="particles",
        alt="Three panels. First, a chain with a living end and four free monomers beside it. Second, a longer chain with a closed end on each side and no free monomer. Third, two short pieces, each with one closed and one living end, and free monomers between them.")
def f(c):
    page(c, FULL, 2.0)
    wide = (W - 0.2) / 3
    for k, (top, below) in enumerate(TEXT):
        x0 = 0.1 + k * wide
        panel(c, x0 + 0.05, 0.1, x0 + wide - 0.05, 4.95)
        words(c, x0 + wide / 2, 4.55, top)
        words(c, x0 + wide / 2, 0.5, below)

        def zig(a, b, y, x0=x0):
            return [(x0 + 0.5 + 0.28 * j, y + (0.13 if j % 2 else 0)) for j in range(a, b)]
        if k == 0:
            strand(c, zig(0, 8, 2.4), "x*", 0.11)
            for q in ((3.2, 2.9), (3.75, 2.35), (3.35, 1.8), (3.8, 3.4)):
                free(c, (x0 + q[0], q[1]), 0.11)
        elif k == 1:
            strand(c, zig(0, 13, 2.4), "xx", 0.11)
        else:
            strand(c, zig(0, 5, 2.4), "x*", 0.11)
            strand(c, zig(9, 13, 2.4), "*x", 0.11)
            for q in ((2.35, 3.05), (2.4, 1.75), (2.0, 3.5), (2.75, 3.6)):
                free(c, (x0 + q[0], q[1]), 0.11)
