"""M3, Chapter 14, fig:las-check-guest. Copper with a little zinc, and zinc with a little copper, drawn as circles."""

from _m3_14 import (
    BACK,
    COPPER,
    FULL,
    GREY,
    WRONG,
    ZINC,
    ball,
    figure,
    page,
    rect,
    says,
    tint,
    words,
)

POTS = (("Cu", "Zn", {(1, 0), (4, 2)}), ("Zn", "Cu", {(3, 0), (1, 2)}))


@figure("m3-14-check-which-guest", size=(FULL, 2.35), kind="drawing",
        alt="Two pots of melt with an arrow of oxygen above each. In the left pot two atoms of zinc sit among atoms of copper. In the right pot two atoms of copper sit among atoms of zinc.")
def which(c):
    page(c, FULL, 2.35)
    ink = {"Cu": COPPER, "Zn": ZINC}
    for k, (host, guest, places) in enumerate(POTS):
        x = 0.25 + 6.7 * k
        rect(c, x + 0.6, 1.35, x + 5.6, 4.2, colour=GREY, fill=tint(GREY, 0.88), layer=BACK, width=0.6)
        c.path([(x + 0.55, 4.6), (x + 0.55, 1.3), (x + 5.65, 1.3), (x + 5.65, 4.6)], width=2.4)
        c.path([(x + 3.1, 5.4), (x + 3.1, 4.45)], arrow="->", color=WRONG, width=2.0)
        words(c, x + 3.6, 5.1, r"$\mathrm{O_2}$", colour=WRONG)
        for j in range(3):
            n = 6 if j % 2 == 0 else 5
            for i in range(n):
                w = guest if (i, j) in places else host
                ball(c, x + (1.0 if n == 6 else 1.42) + 0.84 * i, 3.75 - 0.95 * j, 0.36, ink[w], w, 0.35 if w == guest else 0.78)
        words(c, x + 3.1, 0.85, ("left", "right")[k])
    says(c, 13.2, 0.3, "model")
