"""P5, Chapter 10, fig:wid-check-area. A high thin line and a low broad one, on squared paper."""

from _p5_10 import FLY, GRID, MEET, Graph, figure, lorentz, page, say, says

WIDE, H = 4.6, 2.2


@figure("p5-10-check-area-or-height", size=(WIDE, H), kind="graph",
        alt="Two hills over squared paper at the same place on two scales. The hill P on the left is 8 boxes high and 1 box wide at half height. The hill Q on the right is 4 boxes high and 4 boxes wide at half height.")
def draw(c):
    page(c, WIDE, H)
    for x0, name, colour, top, w in ((0.4, "P", FLY, 8, 1), (6.0, "Q", MEET, 4, 4)):
        g = Graph(c, (x0, 0.95, x0 + 5.25, 0.95 + 9 * 5.25 / 12), (-6, 6), (0, 9))
        for v in range(-6, 7):
            c.segment((g.x(v), g.r[1]), (g.x(v), g.r[3]), color=GRID, width=0.7)
        for v in range(1, 10):
            c.segment((g.r[0], g.y(v)), (g.r[2], g.y(v)), color=GRID, width=0.7)
        p = [(k / 20, top * lorentz(k / 20, 0, w)) for k in range(-120, 121)]
        g.area(p, colour, 0.75)
        g.line(p, colour, 1.6)
        g.frame(xticks=[(0, "0")], grid=False)
        say(c, x0 + 0.3, g.y(8.4), f"tube {name}", pos="right", color=colour, size="normalsize")
    say(c, WIDE * 2.54 - 0.4, 0.2, "distance from the middle; absorbance upwards", pos="left", color="mutedtext")
    says(c, WIDE * 2.54 - 0.4, 5.2, "invented")
