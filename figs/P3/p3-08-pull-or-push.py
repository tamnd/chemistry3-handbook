"""P3, Chapter 8, fig:fug-pull-push. The same gas cold and hot: pairs that stay for a while, and molecules that bounce off."""

from _p3_08 import HEAT, WORK, grey, page, rect, words

from chb.figlib import FULL, figure, particles

COLD_PAIRS = (((1.75, 4.1), 20), ((4.1, 2.35), 100), ((3.3, 5.35), 150))
COLD_FREE = ((4.95, 4.55, 40, 0.45), (1.35, 2.2, 75, 0.4), (0.95, 5.55, -30, 0.4))
HOT_FREE = ((8.0, 5.45, -10, 1.1), (10.3, 5.35, -75, 1.0), (12.35, 5.5, 205, 1.0), (7.95, 4.1, 5, 1.1), (11.2, 3.55, 40, 1.0), (12.35, 2.3, 105, 0.95),
            (8.0, 1.95, 60, 1.0), (9.5, 3.15, -45, 1.0), (11.1, 1.9, 175, 1.0))


@figure("p3-08-pull-or-push", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="Two boxes with nine nitrogen molecules each. In the cold box six of them stand in three pairs and the arrows of motion are short; B is negative. In the hot box all nine "
            "are single and the arrows are long; B is positive.")
def two(c):
    page(c, FULL, 2.8)
    import math
    assert 2 * len(COLD_PAIRS) + len(COLD_FREE) == len(HOT_FREE) == 9
    for x, name, col in ((0.45, "cold", WORK), (7.35, "hot", HEAT)):
        rect(c, x, 1.4, x + 5.6, 6.1, "white", "ink", 1.1)
        words(c, x + 2.8, 6.55, name, col)
    r = 0.2
    def one(x, y, a, d, col, turn):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.arrow((x + 0.42 * u[0], y + 0.42 * u[1]), (x + (0.42 + d) * u[0], y + (0.42 + d) * u[1]), color=col, width=1.2)
        particles.molecule(c, (x, y), "N2", r=r, turn=turn)
    for (x, y), a in COLD_PAIRS:
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.circle((x, y), 0.68, n=60, fill="#E3EBFB", color=WORK, width=0.8, dash="dashed")
        for s in (-1, 1):
            particles.molecule(c, (x - s * 0.22 * u[1], y + s * 0.22 * u[0]), "N2", r=r, turn=a)
    for k, (x, y, a, d) in enumerate(COLD_FREE):
        one(x, y, a, d, WORK, 50 * k + 15)
    for k, (x, y, a, d) in enumerate(HOT_FREE):
        one(x, y, a, d * 0.95, HEAT, 47 * k)
    words(c, 3.25, 0.9, "the pull wins: $B < 0$", WORK)
    words(c, 10.15, 0.9, "the size wins: $B > 0$", HEAT)
    grey(c, 6.73, 0.35, "not to scale")
