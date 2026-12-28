"""M2, Chapter 8, fig:mse-three-views. Silicon for the eye, as atoms and on paper."""

from _m2_08 import (
    ATOM,
    ELECTRON,
    FULL,
    HOLE,
    LOOK,
    dot,
    figure,
    lump,
    net,
    page,
    rungs,
    say,
    tint,
)


@figure("m2-08-three-views-silicon", size=(FULL, 2.7), kind="three-views",
        alt="Three pictures of silicon. For the eye: a grey piece. The atoms: a cube with the net of silicon, where one electron has left a bond and an empty place stays behind. On "
            "paper: a filled band below, an empty band above, one electron in the upper band and one empty place in the lower band, with the gap between them.")
def views(c):
    page(c, FULL, 2.7)
    for x in (4.25, 9.0):
        c.segment((x, 0.35), (x, 6.45), color="muted", width=0.6)
    say(c, 2.05, 6.25, "for the eye")
    say(c, 6.6, 6.25, "the atoms")
    say(c, 11.3, 6.25, "on paper")
    lump(c, 2.05, 3.6, 2.6, LOOK["Si"])
    say(c, 2.05, 1.15, "a grey piece", "with a shine")
    at = net(c, 6.6, 3.75, 2.9, tint(ATOM, 0.4), tint(ATOM, 0.4), r=0.075)
    p, q = at((0.75, 0.25, 0.75)), at((1, 0, 1))
    hole = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    dot(c, *hole, ink=HOLE)
    dot(c, 8.55, 5.55)
    c.path([(hole[0] + 0.1, hole[1] + 0.16), (8.4, 5.45)], color=ELECTRON, width=0.9, arrow="->")
    say(c, 6.6, 1.15, "an electron has left its bond,", "and its place is empty")
    rungs(c, 11.3, 2.0, 1.5, 3.0, 1)
    rungs(c, 11.3, 2.0, 4.1, 5.5, 0)
    dot(c, 11.6, 4.15)
    dot(c, 11.6, 2.95, ink=HOLE)
    c.path([(12.6, 3.02), (12.6, 4.08)], color="ink", width=0.8, arrow="<->")
    say(c, 10.05, 3.55, "gap", pos="right")
    say(c, 11.3, 1.15, "a full band and", "an empty one")
