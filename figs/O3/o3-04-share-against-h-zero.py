"""O3, Chapter 4, fig:sup-share. The share of benzoic acid with one more proton, at H0 = -9. Still picture of interactive/share-against-h-zero."""

from _o3_04 import GREY, IN, OUT, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = 2.8
PK, SHOWN = -7.8, -9.0


def share(h):
    return 100 / (1 + 10 ** (h - PK))


@figure("o3-04-share-against-h-zero", size=(FULL, H), kind="graph",
        alt="A curve of the share with the proton against the acidity function from -4 on the left to -12 on the right. It is 50 percent at -7.8. A point stands at -9 and 94 "
            "percent. Beside it twenty rings for twenty molecules, nineteen of them with a plus.")
def curve(c):
    page(c, FULL, H)
    f = pl.Frame(c, (4, 12), (0, 100), box=(1.4, 1.15, 9.0, 6.3))
    f.axes("", "", xticks=(), yticks=range(0, 101, 25), grid=False)
    for h in range(4, 13):
        x, y = f.pts([h], [0])[0]
        c.segment((x, y), (x, y - 0.1), color="ink", width=0.8)
        words(c, x, y - 0.35, f"${-h}$", "mutedtext")
    words(c, 5.2, 0.3, r"$H_0$ (to the right: stronger acid)")
    words(c, 0.2, 6.75, "share with the proton, in percent", pos="right")
    f.curve(lambda x: share(-x), 4, 12, color=IN, width=1.5)
    half, foot = f.pts([-PK], [50])[0], f.pts([-PK], [0])[0]
    c.segment(half, foot, color=GREY, width=0.8, dash="dashed")
    words(c, half[0] + 0.12, foot[1] + 0.35, f"half at ${PK}$", GREY, "right")
    p = f.pts([-SHOWN], [share(SHOWN)])[0]
    c.circle(p, 0.13, fill=OUT, color=OUT, width=0.6)
    words(c, p[0] + 0.05, p[1] - 0.45, f"{share(SHOWN):.0f}", OUT, "right")
    n = round(share(SHOWN) / 5)
    for k in range(20):
        x, y = 10.05 + 0.72 * (k % 5), 5.4 - 0.85 * (k // 5)
        on = k < n
        c.circle((x, y), 0.29, fill=tint(OUT, 0.55) if on else "white", color=OUT if on else GREY, width=0.9)
        if on:
            c.segment((x - 0.13, y), (x + 0.13, y), color="ink", width=1.0)
            c.segment((x, y - 0.13), (x, y + 0.13), color="ink", width=1.0)
    words(c, 11.5, 2.1, f"{n} of 20 molecules")
    words(c, 11.5, 1.6, "have the proton")
