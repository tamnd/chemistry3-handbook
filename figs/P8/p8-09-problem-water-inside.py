"""P8, Chapter 9: a drop of water in oil with its coat of molecules, cut open."""

from _p8_09 import BACK, EDGE, FULL, OILEDGE, WATER, bend_of, figure, page, polar, rect, soap, tint, words

R, TALL, N = 1.15, 0.95, 24


@figure("p8-09-problem-water-inside", size=(0.95 * FULL, 2.4), kind="drawing",
        alt="A blue drop of water with the radius r in yellow oil. Around it stand molecules with their heads at the water and their tails outwards, over "
            "the length l.")
def inside(c):
    page(c, 0.95 * FULL, 2.4)
    rect(c, 0.15, 0.15, 12.65, 5.95, None, 0.5, "#FBF0D0", BACK)
    m = (6.4, 3.05)
    c.circle(m, R, color=EDGE, width=1.0, fill=tint(WATER, 0.7))
    for k in range(N):
        a = 360 * (k + 0.5) / N
        soap(c, polar(m, a, R + 0.12), a, -1, TALL, 0.12, bend=bend_of(k, 14), width=1.0)
    rim = R + 0.23 + TALL
    c.circle(m, rim, color=OILEDGE, width=1.0, dash="dashed")
    c.path([m, polar(m, 180, R)], arrow="->", width=1.1)
    words(c, m[0] - 0.5, m[1] + 0.27, "$r$")
    words(c, m[0] + 0.15, m[1] - 0.45, "water", colour=EDGE)
    c.path([(m[0] + R + 0.23, 0.55), (m[0] + rim, 0.55)], arrow="<->", width=1.0)
    for x in (R + 0.23, rim):
        c.segment((m[0] + x, 0.45), (m[0] + x, m[1] - 0.05), color="muted", width=0.6, dash="dotted")
    words(c, m[0] + rim + 0.12, 0.55, "length $l$ of the tails", pos="right")
    words(c, 1.4, 5.4, "oil", colour=OILEDGE)
