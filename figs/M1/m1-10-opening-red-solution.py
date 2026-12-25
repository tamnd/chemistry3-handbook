"""M1, Chapter 10: opening red solution."""

from _m1_10 import BACK, RADICAL, arrow, page, strand, tint, words

from chb.figlib import FULL, figure


H = 2.35


@figure("m1-10-opening-red-solution", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three closed vessels with a red liquid. After the first growth short chains with bright ends are in it. After a long rest the picture is the same. After "
            "more monomer the liquid stands higher and the same number of chains is twice as long.")
def opening(c):
    page(c, FULL, H)
    for k, (level, n, what) in enumerate(((2.6, 5, "after the first growth"), (2.6, 5, "after a long rest"), (3.2, 10, "after more monomer"))):
        x = 0.55 + 4.4 * k
        c.rounded_rect(x, 1.1, x + 3.5, 4.75, 0.45, fill="white", color=None, layer=BACK)
        c.rounded_rect(x, 1.1, x + 3.5, 1.1 + level, 0.45, fill=tint(RADICAL, 0.68), color=None, layer=BACK)
        c.polygon([(x, 1.6), (x + 3.5, 1.6), (x + 3.5, 1.1 + level), (x, 1.1 + level)], fill=tint(RADICAL, 0.68), color=None, layer=BACK)
        c.segment((x, 1.1 + level), (x + 3.5, 1.1 + level), color=RADICAL, width=1.2)
        c.rounded_rect(x, 1.1, x + 3.5, 4.75, 0.45, color="ink", width=1.3)
        c.segment((x + 0.4, 4.75), (x + 3.1, 4.75), color="ink", width=3.2)
        for j in range(5):
            strand(c, x + 0.3 + (0 if n > 5 else 0.6 * (j % 2)), 1.5 + j * (0.43 if n == 5 else 0.56), n, "pair", step=0.255 if n > 5 else 0.26, r=0.085)
        words(c, x + 1.75, 0.55, what)
        if k:
            arrow(c, (x - 0.78, 2.6), (x - 0.12, 2.6))
