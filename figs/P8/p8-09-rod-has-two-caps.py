"""P8, Chapter 9: two short rods and one long rod with the same molecules."""

from _p8_09 import FULL, OILEDGE, REPEL, capsule, figure, page, pool, words

N, CAPS, HALF = 8, 6, 0.95                   # heads along one side and round one end of a short rod in the drawing
assert 2 * (2 * N + 2 * CAPS) == 2 * (2 * N + CAPS) + 2 * CAPS


@figure("p8-09-rod-has-two-caps", size=(FULL, 2.55), kind="drawing",
        alt="Above: two short rods, each cut along its axis, with four round ends together. The heads of the ends are orange and stand farther "
            "apart than the red ones of the middle. Below: one long rod with the same number of molecules and only two ends.")
def caps(c):
    page(c, FULL, 2.55)
    pool(c, 0.1, 0.1, 13.36, 6.38, skin=False, light=0.9)
    for x in (3.0, 7.9):
        capsule(c, (x, 4.65), HALF, N, CAPS, tall=0.72, r=0.12, cap=REPEL)
    m, h = 2 * N + CAPS, HALF * (2 * N + CAPS) / N
    assert 2 * m + 2 * CAPS == 2 * (2 * N + 2 * CAPS)
    capsule(c, (5.45, 1.75), h, m, CAPS, tall=0.72, r=0.12, cap=REPEL)
    words(c, 10.3, 4.65, ["four caps", "to pay"], pos="right")
    words(c, 10.3, 1.75, ["two caps to pay,", "the same molecules"], pos="right")
    c.path([(5.45, 3.35), (5.45, 3.0)], arrow="->", width=1.4)
    words(c, 11.7, 3.2, ["orange: heads of a cap,", "with too much room"], colour=OILEDGE)
