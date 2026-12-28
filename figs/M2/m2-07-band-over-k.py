"""M2, Chapter 7, fig:rtb-band-over-k. The band of a chain, with the orbital at three places of it."""

from _m2_bands import (
    BACK,
    BAND,
    FULL,
    MARK,
    band,
    beads,
    figure,
    k_frame,
    math,
    np,
    page,
    say,
)


@figure("m2-07-band-over-k", size=(FULL, 3.0), kind="graph",
        alt="Left: a curve over k from 0 to pi over a. It starts flat at alpha plus 2 beta, is steepest at alpha in the middle and ends flat at alpha minus 2 beta. An arrow "
            "shows its width of 4 beta. Right: the orbitals at the three marked points, all plus at the bottom, plus nothing minus nothing in the middle, plus minus plus "
            "minus at the top.")
def curve(c):
    page(c, FULL, 3.0)
    f = k_frame(c, (2.0, 1.2, 6.6, 6.7))
    for v, name in ((-2, r"\alpha + 2\beta"), (0, r"\alpha"), (2, r"\alpha - 2\beta")):
        c.segment(f(0, v), f(math.pi, v), color="muted", width=0.7, dash="dashed", layer=BACK)
        c.label(f(0, v), name, pos="left", gap=4)
    c.path([f(t, band(t)) for t in np.linspace(0, math.pi, 100)], color=BAND, width=2.2)
    c.path([f(0.35, -2), f(0.35, 2)], color="ink", width=0.8, arrow="<->")
    c.label(f(0.35, 0.9), r"W = 4|\beta|", pos="right", gap=3, halo=True)
    for t, word in ((0, "all the same sign"), (math.pi / 2, "each second one is empty"), (math.pi, "each neighbour is turned over")):
        p = f(t, band(t))
        c.circle(p, 0.1, color=None, fill=BAND, layer=MARK)
        c.segment((p[0] + 0.15, p[1]), (7.9, p[1]), color="muted", width=0.6, dash="dotted", layer=BACK)
        beads(c, 8.5, p[1], [math.cos(t * j) for j in range(6)], step=0.8, r=0.33)
        say(c, 10.5, p[1] - 0.68, word, color="mutedtext")
    c.label((2.0, 6.95), "E", pos="left", gap=4)
