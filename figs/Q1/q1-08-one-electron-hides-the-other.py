"""Q1, Chapter 8, fig:hli-one-electron-hides-the-other. The narrow and the best cloud around the same two protons."""

from _q1_08 import INK, NEAR, SQUARE, cloud, nucleus, page, text

from chb.figlib import figure

H = 2.5


@figure("q1-08-one-electron-hides-the-other", size=(NEAR, H), kind="drawing",
        alt="Two round clouds of the same darkness steps. The left one, zeta equals 2, is smaller than the right one, zeta equals 1.69. In the middle of both is the same nucleus with two protons.")
def clouds(c):
    page(c, NEAR, H)
    for x, zeta, words in ((3.3, 2.0, r"$\zeta = 2$"), (9.4, 1.6875, r"$\zeta = 1.69$")):
        cloud(c, x, 3.6, zeta, 2.2)
        nucleus(c, x, 3.6)
        text(c, x, 0.45, words, SQUARE)
    text(c, 6.35, 5.75, "two protons in both", INK)
    for x in (3.55, 9.15):
        c.segment((6.35 + (0.15 if x > 6 else -0.15), 5.5), (x, 3.78), color=INK, width=0.6)
