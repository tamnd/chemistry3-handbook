"""M1, Chapter 1, fig:btl-find-the-unit. A piece of polypropylene and one window round one unit."""

from _m1_01 import ONE, PP, Strip, page, words

from chb.figlib import FULL, figure


@figure("m1-01-find-the-unit-in-a-chain", size=(FULL, 1.45), kind="structure",
        alt="A zigzag chain with twelve corners. A short branch sticks up at every second corner. A tinted window holds two corners, and one of them has its branch.")
def chain(c):
    page(c, FULL, 1.45)
    s = Strip(c, PP * 6, 6.73, 2.1, bond=0.98, centre=True)
    x0, y0, x1, _ = s.window(4, 6, ONE, pad=0.45)
    words(c, (x0 + x1) / 2, y0 - 0.35, "the smallest piece that comes back", ONE)
