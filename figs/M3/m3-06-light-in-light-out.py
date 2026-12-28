"""M3, Chapter 6, fig:jnc-in-and-out. The same gap takes a photon and gives a photon."""

from _m3_06 import (
    ELECTRON,
    FULL,
    HOLE,
    axis,
    dot,
    figure,
    page,
    rungs,
    say,
    visible,
    wave,
)

COLOURS = "real"


@figure("m3-06-light-in-light-out", size=(FULL, 2.7), kind="graph",
        alt="Two pictures of a full lower band and an empty upper band. Left, a wavy arrow comes in and an electron goes up over the gap, leaving an empty ring. Right, an electron at the "
            "bottom of the upper band falls into a ring at the top of the lower band, and a wavy arrow goes out.")
def both(c):
    page(c, FULL, 2.7)
    axis(c, 0.55, 1.2, 6.0)
    for x, words in ((4.4, "light goes in"), (9.0, "light comes out")):
        rungs(c, x, 2.4, 1.2, 2.7, 1, n=8)
        rungs(c, x, 2.4, 4.3, 5.8, 0, n=8)
        say(c, x, 0.55, words)
    blue = visible(467)
    wave(c, (1.3, 3.5), (4.15, 3.5), blue, n=4)
    c.path([(4.4, 2.65), (4.4, 4.75)], color=ELECTRON, width=1.4, arrow="->")
    dot(c, 4.4, 4.93, r=0.15)
    dot(c, 4.4, 2.5, HOLE, r=0.15)
    dot(c, 9.0, 4.4, r=0.15)
    dot(c, 9.0, 2.6, HOLE, r=0.15)
    c.path([(9.0, 4.22), (9.0, 2.8)], color=ELECTRON, width=1.4, arrow="->")
    wave(c, (9.25, 3.5), (12.1, 3.5), blue, n=4)
    c.path([(6.7, 2.75), (6.7, 4.25)], color="ink", width=0.9, arrow="<->")
    say(c, 6.55, 3.5, "gap", pos="left")
    say(c, 10.35, 4.45, "electron", pos="right")
    say(c, 10.35, 2.55, "electron hole", pos="right")
