"""M3, Chapter 14, fig:las-left-after-rounds. (c (1 - s))^k for three shares of collecting, with s = 0.05."""

from _m3_14 import (
    FULL,
    METAL,
    PULL,
    SCRAP,
    WRONG,
    figure,
    mark,
    page,
    plot,
    says,
    words,
)

ROWS = ((0.90, PULL), (0.75, SCRAP), (0.50, WRONG))


@figure("m3-14-left-after-rounds", size=(FULL, 2.95), kind="graph",
        alt="Share left in percent against rounds from 0 to 10. With 90 percent collected it falls to 46 after five rounds and 21 after ten. With 75 percent it falls to 18 after five. With 50 percent it falls to 23 after two and to 2 after five.")
def left(c):
    page(c, FULL, 2.95)
    at = plot(c, (1.7, 1.3, 11.0, 6.4), (0, 10), (0, 100), tuple(range(11)), (0, 50, 100), "rounds through the melt", "left of the first metal, in percent", grid=True)
    c.segment(at(0, 50), at(10, 50), color=METAL, width=1.0, dash="dashed")
    for share, ink in ROWS:
        q = share * 0.95
        pts = [at(k, 100 * q**k) for k in range(11)]
        c.path(pts, color=ink, width=1.3)
        for p in pts:
            mark(c, *p, colour=ink, r=0.075)
    for k, share, ink, word in ((3.2, 0.90, PULL, r"90 \% collected"), (2.75, 0.75, SCRAP, r"75 \%"), (0.9, 0.50, WRONG, r"50 \%")):
        x, y = at(k, 100 * (share * 0.95) ** k)
        if share == 0.50:
            words(c, x - 0.12, y - 0.35, word, pos="left", gap=0, colour=ink)
        else:
            words(c, x + 0.15, y + 0.3, word, pos="right", gap=0, colour=ink)
    for share, ink, dy in ((0.90, PULL, 0), (0.75, SCRAP, 0.08)):
        v = 100 * (share * 0.95) ** 10
        words(c, 11.2, at(10, v)[1] + dy, f"{v:.0f}", pos="right", gap=0, colour=ink)
    says(c, 13.2, 0.15, "model")
