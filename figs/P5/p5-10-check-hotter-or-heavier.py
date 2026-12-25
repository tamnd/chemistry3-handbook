"""P5, Chapter 10, fig:wid-check-hot. Two lines at one place, one twice as wide."""

from _p5_10 import FLY, GREY, MEET, Graph, figure, gauss, page, say, says

WIDE, H = 4.6, 2.35


@figure("p5-10-check-hotter-or-heavier", size=(WIDE, H), kind="graph",
        alt="Two bells of the same height at the same place. At half height the bell A is two units wide and the bell B, dashed, is four units wide.")
def draw(c):
    page(c, WIDE, H)
    g = Graph(c, (0.4, 0.95, WIDE * 2.54 - 0.3, 5.1), (-6, 6), (0, 1.1))
    for w, colour, name, at in ((2, FLY, "A", (-0.62, 0.25)), (4, MEET, "B", (2.55, 0.42))):
        g.line([(k / 25, gauss(k / 25, 0, w)) for k in range(-150, 151)], colour, 1.6, "solid" if name == "A" else "dashed")
        say(c, g.x(at[0]) + 0.1, g.y(at[1]), f"gas {name}", pos="right", color=colour, size="normalsize")
    c.segment((g.x(-6), g.y(0.5)), (g.x(6), g.y(0.5)), color="#9CA3AF", width=0.7, dash="dotted")
    say(c, g.x(-5.9), g.y(0.5) + 0.25, "half height", pos="right", color=GREY)
    g.frame(xticks=[(k, str(k).replace("-", "−")) for k in range(-6, 7)], grid=False)
    g.names("distance from the middle, in units of our own", low=0.72)
    says(c, WIDE * 2.54 - 0.3, 4.9, "invented")
