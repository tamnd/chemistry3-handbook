"""F6, Chapter 11, fig:irb-weights. The mean atomic weight against the barium atoms for each radium atom, with the weights of the thesis."""

from _f6_11 import FULL, GREY, Graph, INK, SOURCE, dot, figure, math, mean, page, say, share

PRINTED = (140, 141, 145.8, 173.8)


@figure("f6-11-weights-of-the-salt", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph. The lower axis shows the barium atoms for each radium atom, from 100,000 at the left to a hundredth at the right, each step ten times smaller. The side shows the mean atomic weight from 130 to 230. The curve stays flat at 137 down to about a hundred, "
            "then it climbs as an S and stays at 225. Blue dots from the thesis lie on it at 140, 141, 145.8, 173.8, and the last one at 225.")
def weights(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.1, 1.25, 13.2, 7.0), (-5, 2.4), (128, 232))
    g.frame((137, 160, 180, 200, 225), tuple((-k, w) for k, w in ((5, "100,000"), (4, "10,000"), (3, "1000"), (2, "100"), (1, "10"), (0, "1"), (-1, "0.1"), (-2, "0.01"))))
    pts = [(-5 + 7.4 * k / 300, mean(1 / (10 ** (5 - 7.4 * k / 300) + 1))) for k in range(301)]
    g.line(pts, color=INK, width=1.8)
    c.segment((g.x(-math.log10(87)), 1.25), (g.x(-math.log10(87)), g.y(150)), color=GREY, width=0.9, dash="dashed")
    say(c, g.x(-math.log10(87)) - 0.12, g.y(150) + 0.4, ["left of this mark the", "balance sees nothing"], pos="left", color=GREY)
    for m in PRINTED:
        x = -math.log10(1 / share(m) - 1)
        dot(c, *g.at(x, m))
        dx, dy, pos = {140: (0, -0.36, "center"), 141: (0.16, -0.2, "right")}.get(m, (-0.2, 0.12, "left"))
        say(c, g.x(x) + dx, g.y(m) + dy, str(m), pos=pos, color=SOURCE)
    dot(c, *g.at(2.2, 225))
    say(c, g.x(2.2), g.y(225) - 0.4, "225", color=SOURCE)
    say(c, 0.4, 7.3, "mean atomic weight of the metal", pos="right", color=GREY)
    say(c, 7.1, 0.35, "barium atoms for each radium atom", color=GREY)
    dot(c, 1.6, 6.3)
    say(c, 1.8, 6.3, "weight as printed in the thesis", pos="right", color=SOURCE)
