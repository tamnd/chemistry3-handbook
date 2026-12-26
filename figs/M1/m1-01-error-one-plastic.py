"""M1, Chapter 1, fig:btl-error-one-plastic. One bucket for all, struck out, and the same six pieces in three groups."""

from _m1_01 import ONE, PIECES, RIGHT, THREE, TWO, WRONG, bucket, cross, group, hook, page, panel, slab, words

from chb.figlib import FULL, figure

W = FULL * 0.95


@figure("m1-01-error-one-plastic", size=(W, 1.95), kind="drawing",
        alt="Left a bucket with the word plastic and six pieces above it, struck out in red. Right the same six pieces in three groups: three that float in both liquids, one that floats only in salt water, two that sink in both.")
def error(c):
    page(c, W, 1.95)
    panel(c, 0.15, 0.2, 5.0, 4.75, colour=WRONG, k=0.97)
    bucket(c, 2.55, 0.65, 1.35)
    words(c, 2.55, 1.45, "plastic")
    for k, rho in enumerate(PIECES.values()):
        slab(c, 1.25 + 0.52 * k, 3.75 + 0.18 * (k % 2), 0.42, 0.3, group(rho), angle=(-20, 15, 30, -10, 25, -30)[k])
    cross(c, 4.55, 4.3, 0.22)
    panel(c, 5.35, 0.2, W * 2.54 - 0.15, 4.75, colour=RIGHT, k=0.97)
    for k, (colour, t) in enumerate(((ONE, "float in both"), (TWO, "only in salt water"), (THREE, "sink in both"))):
        y = 3.65 - 1.3 * k
        for j in range(sum(group(rho) == colour for rho in PIECES.values())):
            slab(c, 6.1 + 0.75 * j, y, 0.6, 0.38, colour)
        words(c, 8.6, y, t, colour, pos="right")
    hook(c, 12.2, 4.3)
