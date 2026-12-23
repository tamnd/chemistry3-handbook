"""P4, Chapter 15, fig:clo-one-mechanism. The rate against the peroxide on logarithmic axes, with the two simple laws as dashed lines."""

from _p4_15 import FULL, HIDDEN, IOD, NEW, OLD, PER, frame, lines, math, page, share

from chb.figlib import figure


@figure("p4-15-one-mechanism-two-ends",
        size=(FULL, 2.6),
        aspect="auto",
        kind="graph",
        alt="A graph of the rate against x, from 0.01 to 100, both on logarithmic axes. The curve climbs with the slope 1 on the "
        "left and becomes flat on the right. Two dashed lines, one climbing and one flat, cross at x = 1. There the curve lies "
        "at one half of the crossing.")
def one_mechanism_two_ends(c):
    page(c, FULL, 2.6)
    f = frame(c, (-2, 2), (-2, 1), (1.6, 1.2, 9.6, 5.9))
    f.axes(
        "x",
        "r",
        "",
        "",
        xticks=range(-2, 3),
        yticks=(-2, -1, 0, 1),
        xticklabels=["0.01", "0.1", "1", "10", "100"],
        yticklabels=["0.01", "0.1", "1", "10"],
    )
    f.curve(lambda u: u, -2, 1, color=NEW, width=1.0, dash="dashed")
    f.curve(lambda u: 0.0, -2, 2, color=OLD, width=1.0, dash="dashed")
    f.curve(lambda u: u + math.log10(share(10**u)), -2, 2, color=HIDDEN, width=2.0)
    c.point(f(0, math.log10(0.5)), color=HIDDEN, r=2.4)
    c.text(f(0.1, -0.47), "at $x$ = 1: one half", pos="right", gap=2, color=HIDDEN)
    c.text(f(-1.75, -1.2), "slope 1", pos="right", gap=0, color=HIDDEN)
    c.text(f(1.95, -0.22), "flat", pos="left", gap=0, color=HIDDEN)
    c.text((5.6, 0.25), "more peroxide", pos="center", color="muted")
    lines(c, 10.5, 5.2, "form of 2025:", "$r \\sim [" + IOD + "]\\,[" + PER + "]$", color=NEW, step=0.55)
    lines(c, 10.5, 3.6, "form of 2019:", "$r \\sim [" + IOD + "]^2$", color=OLD, step=0.55)
    lines(c, 10.5, 2.0, "the whole law", color=HIDDEN)
