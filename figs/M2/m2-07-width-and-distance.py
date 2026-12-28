"""M2, Chapter 7, fig:rtb-distance. The band of a model chain against the distance of the atoms. The link falls by the factor e for each 60 pm."""

from _m2_bands import (
    BAND,
    FULL,
    FULLC,
    MAIN,
    chain,
    figure,
    math,
    np,
    page,
    pl,
    say,
    tint,
)

LENGTH, AT, LINK = 60.0, 250.0, 1.0


def link(d):
    return LINK * math.exp(-(d - AT) / LENGTH)


@figure("m2-07-width-and-distance", size=(FULL, 2.9), kind="graph",
        alt="A graph of energy against the distance of neighbours, from 230 to 500 picometres. At the right all levels lie in one thin line. To the left the line opens like a "
            "trumpet into a band, with twelve levels drawn at four distances.")
def width(c):
    page(c, FULL, 2.9)
    f = pl.Frame(c, (225, 510), (-3, 3), box=(1.5, 1.2, 12.4, 6.5))
    d = np.linspace(230, 500, 120)
    up = [f(x, 2 * link(x)) for x in d]
    down = [f(x, -2 * link(x)) for x in d]
    c.polygon(up + down[::-1], color=None, fill=tint(BAND, 0.85))
    c.path(up, color=BAND, width=1.8)
    c.path(down, color=BAND, width=1.8)
    for x in (240, 280, 330, 400):
        for v in chain(12):
            p = f(x, v * link(x))
            c.segment((p[0] - 0.3, p[1]), (p[0] + 0.3, p[1]), color=FULLC, width=1.0, layer=MAIN)
    c.path([(1.5, 1.2), (1.5, 6.7)], color="ink", width=0.9, arrow="->")
    c.path([(1.5, 1.2), (12.7, 1.2)], color="ink", width=0.9, arrow="->")
    for x in (250, 300, 350, 400, 450, 500):
        p = f(x, -3)
        c.segment(p, (p[0], p[1] - 0.1), color="ink", width=0.8)
        c.label((p[0], p[1] - 0.1), str(x), pos="below", gap=2, size="footnotesize")
    c.label((1.4, 6.7), "E", pos="left", gap=3)
    say(c, 6.9, 0.25, "distance of two neighbours, in pm")
    say(c, 10.6, 4.55, "far apart:", "all at one height")
    say(c, 5.0, 6.35, "close together: a wide band", pos="right")
    say(c, 12.6, 1.6, "model", pos="left", color="mutedtext")
