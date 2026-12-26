"""P5, Chapter 10, fig:wid-check-lives. Two lines of the same height, one four times as wide."""

from _p5_10 import FLY, GREY, MEET, Graph, figure, lorentz, page, say, says

WIDE, H = 4.6, 2.35


@figure("p5-10-check-which-lives-longer", size=(WIDE, H), kind="graph",
        alt="Two hills of the same height on one scale of wavenumbers, with marks every unit. At half height the hill P is one unit wide and the hill Q is four units wide.")
def draw(c):
    page(c, WIDE, H)
    g = Graph(c, (0.4, 0.95, WIDE * 2.54 - 0.3, 5.1), (0, 24), (0, 1.12))
    for m, w, colour, name in ((6, 1, FLY, "P"), (16, 4, MEET, "Q")):
        p = [(k / 20, lorentz(k / 20, m, w)) for k in range(481)]
        g.line(p, colour, 1.6, "solid" if name == "P" else "dashed")
        say(c, g.x(m), g.y(1.09), name, color=colour, size="normalsize")
    c.segment((g.x(0), g.y(0.5)), (g.x(24), g.y(0.5)), color="#9CA3AF", width=0.7, dash="dotted")
    say(c, g.x(23.9), g.y(0.5) + 0.25, "half height", pos="left", color=GREY)
    g.frame(xticks=[(k, str(k) if k % 4 == 0 else "") for k in range(25)], grid=False)
    g.names("place, in units of our own", low=0.72)
    says(c, WIDE * 2.54 - 0.3, 5.45, "invented")
