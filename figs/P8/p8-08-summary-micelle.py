"""P8, Chapter 8: the chapter as four cards."""

import math

from _p8_08 import BACK, EDGE, FLAT, FULL, HEAD, KINK, LEFT, OILEDGE, coat, cut, figure, page, panel, pool, singles, surface, words

W = 3.18


@figure("p8-08-summary-micelle", size=(FULL, 2.5), kind="drawing",
        alt="Four cards. The surface: molecules stand on the water, heads down, tails in the air. The kink: a line that falls and then runs "
            "nearly level. The ball: a crowd of molecules with the heads outside. The load: a drop of oil with a coat of heads.")
def cards(c):
    page(c, FULL, 2.5)
    for k, (name, say) in enumerate((("the surface", "first the edges"), ("the kink", "then no more pull"), ("the ball", "sixty at once"),
                                     ("the load", "the fat stays fat"))):
        x = 0.15 + k * (W + 0.14)
        panel(c, x, 0.15, x + W, 6.15, name)
        words(c, x + W / 2, 0.55, say, colour="mutedtext")
    x = 0.15
    pool(c, x + 0.1, 1.05, x + W - 0.1, 3.4)
    surface(c, x + 0.2, x + W - 0.2, 3.4, 9, length=1.0, r=0.14)
    singles(c, [(x + 0.8, 2.1, 30), (x + 2.2, 1.7, 160)], length=0.7, r=0.13)
    x = 0.15 + W + 0.14
    x0, x1, y0, y1 = x + 0.45, x + W - 0.3, 1.35, 5.1
    c.path([(x0, y1 + 0.2), (x0, y0), (x1 + 0.15, y0)], width=1.0)
    at = lambda u, v: (x0 + (x1 - x0) * math.log10(u / 3) / math.log10(60 / 3), y0 + (y1 - y0) * (v - 33) / 25)  # noqa: E731
    p = at(KINK, LEFT[1] + LEFT[0] * math.log10(KINK))
    c.path([at(3, LEFT[1] + LEFT[0] * math.log10(3)), p, at(60, FLAT[1] + FLAT[0] * math.log10(60))], color=EDGE, width=2.0)
    c.circle(p, 0.2, color=HEAD, width=1.6)
    c.segment((p[0], p[1] - 0.2), (p[0], y0), width=1.0, dash="dashed")
    words(c, p[0] + 0.1, y0 + 0.32, "cmc", pos="right")
    words(c, x0 + 0.95, 4.75, "pull", pos="right", colour=EDGE)
    x += W + 0.14
    m = (x + W / 2, 3.25)
    c.circle(m, 1.5, fill="#E3ECF5", color=None, layer=BACK)
    cut(c, m, 18, -1, 0.98, 0.15, core=0.12, bend=24, width=1.0)
    x += W + 0.14
    m = (x + W / 2, 3.25)
    c.circle(m, 1.5, fill="#E3ECF5", color=None, layer=BACK)
    coat(c, m, 1.0, 18, length=0.42, r=0.14)
    words(c, m[0], m[1], "oil", colour=OILEDGE)
