"""M2, Chapter 14, fig:flp-centre. The same push on cold quartz, hot quartz and salt. Quartz is drawn from the data set quartz-cells."""

from _m2_14 import (
    ATOM,
    BAD,
    COLD,
    FULL,
    GOOD,
    HOT,
    MARK,
    arrow,
    figure,
    page,
    quartz,
    say,
    slabs,
    tetrahedra,
    tint,
)


@figure("m2-14-with-a-centre-nothing", size=(FULL, 2.6), kind="drawing",
        alt="Three crystals pressed from the left and from the right. Cold quartz with leaning tetrahedra has a red arrow below it, along the push. Hot quartz with straight tetrahedra and a chess board of salt ions "
            "have a zero below them.")
def centre(c):
    page(c, FULL, 2.6)
    for x, name, ink in ((2.25, "cold quartz", COLD), (6.75, "hot quartz", HOT), (11.25, "salt", ATOM)):
        say(c, x, 6.35, name, color=ink)
        for s in (-1, 1):
            arrow(c, (x + s * 2.05, 3.75), (x + s * 1.62, 3.75), width=2.4)
    for x in (4.5, 9.0):
        c.segment((x, 0.3), (x, 6.5), color="muted", width=0.5)
    for x, t, ink in ((2.25, 298, COLD), (6.75, 900, HOT)):
        slabs(c, tetrahedra(quartz(t), reach=5.4), (x, 3.75), 0.255, ink, dots=False)
    for i in range(-2, 3):
        for j in range(-3, 4):
            plus = (i + j) % 2 == 0
            c.circle((11.25 + 0.55 * i, 3.75 + 0.55 * j), 0.13 if plus else 0.24, color="ink", width=0.6, fill=tint("#7C3AED" if plus else "#0F766E", 0.45))
    arrow(c, (1.75, 1.05), (2.75, 1.05), BAD, 2.6)
    say(c, 2.25, 0.45, "an arrow", color=BAD)
    for x in (6.75, 11.25):
        c.circle((x, 1.05), 0.17, color=GOOD, width=1.8, layer=MARK)
        say(c, x, 0.45, "none", color=GOOD)
