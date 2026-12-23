"""P4, Chapter 15, fig:clo-check-end. Three mixtures P, Q and R on the curve of the rate."""

from _p4_15 import FULL, HIDDEN, frame, math, page, share

from chb.figlib import figure


@figure("p4-15-check-which-end",
        size=(FULL, 2.1),
        aspect="auto",
        kind="graph",
        alt="A curve of the rate against the peroxide on logarithmic axes, first climbing with the slope 1 and then flat. Point P "
        "lies on the climbing part, point Q at the bend, where x = 1, and point R on the flat part. The points are invented.")
def check_which_end(c):
    page(c, FULL, 2.1)
    f = frame(c, (-2, 2), (-2, 0.5), (2.4, 1.1, 10.4, 4.7))
    f.axes(
        "x",
        "r",
        "",
        "",
        xticks=range(-2, 3),
        yticks=(-2, -1, 0),
        xticklabels=["0.01", "0.1", "1", "10", "100"],
        yticklabels=["0.01", "0.1", "1"],
    )
    f.curve(lambda u: u + math.log10(share(10**u)), -2, 2, color=HIDDEN, width=1.8)
    for u, name in ((-1.3, "P"), (0, "Q"), (1.5, "R")):
        q = f(u, u + math.log10(share(10**u)))
        c.point(q, color=HIDDEN, hollow=True, r=2.8)
        c.text((q[0] + 0.12, q[1] - 0.4), name, pos="right", gap=2, color=HIDDEN)
    c.text((11.6, 0.6), "invented", pos="center", color="muted")
