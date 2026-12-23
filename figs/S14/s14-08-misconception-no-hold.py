"""S14, Chapter 8, fig:met-misconception-no-hold. Seven cores without a pool and with it."""

import math

from _s14_08 import FILL, POOL, PUSH, STRUT, around, core, electron, page, spread

from chb.figlib import FULL, figure

D = 1.25


@figure("s14-08-misconception-no-hold", size=(FULL, 2.2), kind="particles",
        alt="On the left seven red cores with a plus and nothing between them; an arrow at each outer core points away from the middle. On the right the same seven cores stand in a green "
            "pool with seven electrons, and there are no arrows.")
def misconception_no_hold(c):
    page(c, FULL, 2.2)
    x, y = 3.4, 3.3
    for p in around(x, y, D):
        core(c, p, r=0.3)
        far = math.dist(p, (x, y))
        if far > 0.1:
            ux, uy = (p[0] - x) / far, (p[1] - y) / far
            c.arrow((p[0] + 0.38 * ux, p[1] + 0.38 * uy), (p[0] + 1.0 * ux, p[1] + 1.0 * uy), color=PUSH, width=2.0)
    x = 10.0
    cores, big = around(x, y, D), D + 0.6
    c.circle((x, y), big, fill=POOL, color=None, layer=FILL)
    for p in spread(7, (x - big, y - big, x + big, y + big), cores, 0.3, 0.13, seed=6, gap=0.35, inside=lambda p: math.dist(p, (x, y)) < big - 0.18):
        electron(c, *p, 0.13)
    for p in cores:
        core(c, p, r=0.3)
    c.text((3.4, 0.42), STRUT + "no pool: they fly apart")
    c.text((10.0, 0.42), STRUT + "with the pool: they stay")
