"""P8, Chapter 9: a rod with two caps, and the same rod closed to a ring."""

from _p8_09 import EDGE, FULL, HEAD, OIL, REPEL, figure, math, page, tint, words

LONG, THICK = 6.4, 0.62


@figure("p8-09-problem-worm-closes", size=(FULL, 1.75), kind="drawing",
        alt="On the left a straight rod of the length L with a round orange cap at each end. An arrow leads to a ring on the right, made of the same rod, "
            "with the radius r and no cap.")
def closes(c):
    page(c, FULL, 1.75)
    x0, y = 0.75, 2.2
    pt, body = 28.35 * THICK, tint(OIL, 0.45)
    for x in (x0, x0 + LONG):
        c.circle((x, y), THICK / 2, color=REPEL, width=2.6, fill=tint(REPEL, 0.55))
    c.path([(x0, y), (x0 + LONG, y)], color=HEAD, width=pt + 2.6)
    c.path([(x0, y), (x0 + LONG, y)], color=body, width=pt - 2.6)
    c.path([(x0, 3.0), (x0 + LONG, 3.0)], arrow="<->", width=1.0)
    words(c, x0 + LONG / 2, 3.35, "length $L$")
    words(c, x0 + LONG / 2, 1.05, "two caps, together $E$", colour=REPEL)
    for x in (x0, x0 + LONG):
        s = 1 if x == x0 else -1
        c.path([(x0 + LONG / 2 - 2.0 * s, 1.15), (x + 0.1 * s, y - 0.5)], arrow="->", width=0.9, color=REPEL)
    c.arrow((8.05, y), (9.0, y), color="ink", width=1.4)
    r = LONG / (2 * math.pi)
    m = (11.15, y)
    c.circle(m, r, color=HEAD, width=pt + 2.6)
    c.circle(m, r, color=body, width=pt - 2.6)
    c.path([m, (m[0] + r * math.cos(0.9), m[1] + r * math.sin(0.9))], arrow="->", width=1.0)
    words(c, m[0] - 0.02, m[1] + 0.42, "$r$")
    words(c, m[0], 0.35, "no caps", colour=EDGE)
