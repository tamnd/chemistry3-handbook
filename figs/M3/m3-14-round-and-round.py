"""M3, Chapter 14, fig:las-round-and-round. A metal in a circle with two holes, 0.90 collected and 0.05 lost in the melt (ex:las-rounds)."""

from _m3_14 import (
    FULL,
    GREY,
    METAL,
    PULL,
    SCRAP,
    WRONG,
    card,
    figure,
    math,
    page,
    rect,
    says,
    tint,
    words,
)

C, S = 0.90, 0.05
Q = C * (1 - S)
assert round(Q, 3) == 0.855


@figure("m3-14-round-and-round", size=(FULL, 3.3), kind="drawing",
        alt="A ring of four stations: thing in use, collected, melt, new thing. An arrow leaves the ring after the use: 10 percent are not collected. Another leaves at the melt: 5 percent go off as oxide. On the right a row of bars for the share that is left after each round: 100, 86, 73, 63, 53, 46 percent.")
def rounds(c):
    page(c, FULL, 3.3)
    x0, y0, r = 3.6, 4.25, 2.0
    names = ((90, "in use"), (0, "collected"), (-90, "melt"), (180, "new thing"))
    for a, b in ((57, 14), (-14, -57), (-123, -166), (166, 123)):
        pts = [(x0 + r * math.cos(math.radians(a + (b - a) * k / 20)), y0 + r * math.sin(math.radians(a + (b - a) * k / 20))) for k in range(21)]
        c.path(pts, arrow="->", color=METAL, width=2.4)
    for a, name in names:
        x, y = x0 + r * math.cos(math.radians(a)), y0 + r * math.sin(math.radians(a))
        card(c, x - 0.95, y - 0.33, x + 0.95, y + 0.33, color=METAL, fill=tint(METAL, 0.85))
        words(c, x, y, name)
    c.path([(5.15, 5.85), (6.15, 6.75)], arrow="->", color=WRONG, width=2.0)
    words(c, 5.9, 7.2, r"not collected, 10 \%", colour=WRONG)
    words(c, 4.55, 4.75, r"90 \%", colour=SCRAP)
    c.path([(4.3, 1.8), (5.3, 1.05)], arrow="->", color=WRONG, width=2.0)
    words(c, 5.4, 0.75, r"oxide on the melt, 5 \%", colour=WRONG, pos="center")
    words(c, 2.75, 2.95, r"95 \%", colour=SCRAP)
    a, b, w = 8.2, 1.9, 0.62
    for k in range(6):
        x, v = a + 0.82 * k, Q**k
        rect(c, x, b, x + w, b + 4.0 * v, colour=PULL, fill=tint(PULL, 0.6))
        words(c, x + w / 2, b + 4.0 * v + 0.24, f"{100 * v:.0f}")
        words(c, x + w / 2, b - 0.3, f"{k}")
    c.segment((a - 0.15, b), (a + 4.9, b), width=0.9)
    words(c, a + 2.35, b - 0.75, "rounds through the melt", colour="mutedtext")
    words(c, a + 2.35, 6.75, "left of the first metal, in percent", colour="mutedtext")
    says(c, 13.2, 0.25, "model")
    c.segment((7.5, 1.3), (7.5, 6.3), color=GREY, width=0.5, dash="dotted")
