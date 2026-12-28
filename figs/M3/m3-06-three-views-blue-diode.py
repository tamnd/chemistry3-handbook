"""M3, Chapter 6, fig:jnc-three-views. A blue diode for the eye, as atoms and on paper."""

from _m3_06 import (
    ATOM,
    BACK,
    ELECTRON,
    FILL,
    FULL,
    HOLE,
    dot,
    figure,
    lamp,
    page,
    rungs,
    say,
    visible,
    wave,
)

COLOURS = "real"
GA, N = "#C9B8E8", "#5B8DEF"


@figure("m3-06-three-views-blue-diode", size=(FULL, 2.8), kind="three-views",
        alt="Three pictures of a blue diode. For the eye: a clear cap with a small blue point. The atoms: a flat net in which each large gallium atom has four small nitrogen atoms "
            "around it, and each nitrogen atom four gallium atoms. On paper: an electron falls from the upper band into an empty seat of the lower band, and a blue wavy arrow leaves.")
def views(c):
    page(c, FULL, 2.8)
    for x in (4.1, 8.75):
        c.segment((x, 0.35), (x, 6.7), color="muted", width=0.6)
    say(c, 2.0, 6.5, "for the eye")
    say(c, 6.45, 6.5, "the atoms")
    say(c, 11.05, 6.5, "on paper")
    lamp(c, 2.0, 2.9, 1.9, visible(467), legs=1.0)
    say(c, 2.0, 1.2, "a bead with", "a bright point")
    d = 0.82
    for i in range(5):
        for j in range(5):
            x, y = 6.45 + (i - 2) * d, 3.95 + (j - 2) * d
            for a, b in ((1, 0), (0, 1)):
                if (i if a else j) < 4:
                    c.segment((x, y), (x + a * d, y + b * d), color=ATOM, width=1.0, layer=BACK)
            metal = (i + j) % 2 == 0
            c.circle((x, y), 0.3 if metal else 0.2, color=ATOM, width=0.7, fill=GA if metal else N, layer=FILL)
    c.circle((4.85, 1.65), 0.2, color=ATOM, width=0.7, fill=GA, layer=FILL)
    say(c, 5.15, 1.65, "gallium", pos="right")
    c.circle((6.75, 1.65), 0.14, color=ATOM, width=0.7, fill=N, layer=FILL)
    say(c, 7.0, 1.65, "nitrogen", pos="right")
    say(c, 6.45, 1.0, "four neighbours each")
    rungs(c, 10.6, 2.2, 1.7, 3.1, 1, n=7)
    rungs(c, 10.6, 2.2, 4.5, 5.9, 0, n=7)
    dot(c, 10.6, 4.6)
    dot(c, 10.6, 3.0, HOLE)
    c.path([(10.6, 4.42), (10.6, 3.2)], color=ELECTRON, width=1.4, arrow="->")
    wave(c, (10.95, 3.8), (12.9, 3.8), visible(467), n=3)
    say(c, 9.25, 3.8, "gap", pos="right")
    say(c, 11.05, 1.2, "a fall over the gap", "gives one photon")
