"""P4, Chapter 15, fig:clo-slide. Still of the moving figure: one glass on the curve of the rate."""

from _p4_15 import FORMED, FULL, HIDDEN, NEW, OLD, PER, USED, frame, lines, math, page, share, tint

from chb.figlib import figure


@figure("p4-15-slide-to-the-other-end",
        size=(FULL, 2.35),
        aspect="auto",
        kind="graph",
        alt="A graph of the rate against the peroxide on logarithmic axes, for iodide 1. A point stands at peroxide 1. Beside it a "
        "bar: of each two hidden molecules one goes forward and one goes back. The order is 0.50 in peroxide and 1.50 in "
        "iodide.")
def slide_to_the_other_end(c):
    page(c, FULL, 2.35)
    f = frame(c, (-2, 2), (-2, 1), (1.6, 1.2, 8.2, 5.2))
    f.axes(
        "[" + PER + "]",
        "r",
        "",
        "",
        xticks=range(-2, 3),
        yticks=(-2, -1, 0, 1),
        xticklabels=["0.01", "0.1", "1", "10", "100"],
        yticklabels=["0.01", "0.1", "1", "10"],
    )
    f.curve(lambda u: u + math.log10(share(10**u)), -2, 2, color=HIDDEN, width=2.0)
    c.point(f(0, math.log10(0.5)), color=HIDDEN, r=2.8)
    c.text(f(0.1, -0.6), "your glass", pos="right", gap=2, color=HIDDEN)
    c.text((9.6, 5.2), "of 100 hidden molecules", pos="right", gap=0, color="muted")
    for x0, x1, col, word in ((9.6, 11.35, NEW, "50 forward"), (11.35, 13.1, OLD, "50 back")):
        c.path([(x0, 4.1), (x1, 4.1), (x1, 4.75), (x0, 4.75)], closed=True, color=col, width=0.8, fill=tint(col, 0.6))
        c.text(((x0 + x1) / 2, 3.75), word, pos="center", color=col)
    lines(c, 9.6, 2.9, "order in peroxide 0.50", color=USED)
    lines(c, 9.6, 2.35, "order in iodide 1.50", color=FORMED)
    lines(c, 9.6, 1.5, "in the middle", color=HIDDEN)
