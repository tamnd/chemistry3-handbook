"""P8, Chapter 9: two rings of cones as books draw them, with 8 and with 12."""

from _p8_09 import FULL, cone, figure, math, page, words


@figure("p8-09-problem-ring-of-cones", size=(0.95 * FULL, 2.3), kind="drawing",
        alt="Two full circles made of cones whose points meet in the middle and whose heads stand outside. The left circle has 8 cones, the right one 12.")
def rings(c):
    page(c, 0.95 * FULL, 2.3)
    for x, n in ((3.3, 8), (9.5, 12)):
        tall = 2.0
        for k in range(n):
            cone(c, (x, 3.2), 90 + 360 * k / n, tall * math.cos(math.pi / n), 0, 2 * tall * math.sin(math.pi / n), r=0.17)
        words(c, x, 0.4, f"{n} cones")
