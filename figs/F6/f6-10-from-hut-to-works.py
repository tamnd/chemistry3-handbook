"""F6, Chapter 10, fig:dye-hut-works. The people of the works in Ludwigshafen on a scale of tens (gardner1915, page 220)."""

from _f6_10 import FULL, GREY, SOURCE, VIOLET, Graph, figure, math, page, rect, say, tint

BARS = ((0.6, "1865", "workmen", 30), (2.0, "1901", "workmen", 6000), (3.1, "1901", "commercial staff", 303), (4.2, "1901", "chemists", 148), (5.3, "1901", "engineers", 75))


@figure("f6-10-from-hut-to-works", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A scale of tens from 1 to 10,000. 30 workmen in 1865. In 1901: 6000 workmen, 303 people in the commercial staff, 148 chemists, 75 engineers and technical experts. At the lowest line, at 1, stands a violet mark: Perkin at his table, 1856.")
def works(c):
    page(c, FULL, 2.6)
    g = Graph(c, (1.4, 1.2, 13.3, 5.8), (0, 6), (0, 4))
    g.frame([(k, f"{10 ** k:,}" if k == 4 else str(10 ** k)) for k in range(5)])
    for u, year, name, n in BARS:
        v = math.log10(n)
        rect(c, g.x(u - 0.35), g.y(0), g.x(u + 0.35), g.y(v), SOURCE, tint(SOURCE, 0.75 if year == "1865" else 0.35), 0.9)
        say(c, g.x(u), g.y(v) + 0.24, str(n), color=SOURCE, size="small")
        say(c, g.x(u), 0.83, [year, name], color="mutedtext")
    c.circle((g.x(1.28), g.y(0)), 0.12, n=30, color=VIOLET, fill=VIOLET, width=0.8)
    say(c, g.x(1.28), g.y(0) + 1.1, ["Perkin", "1856: 1"], color=VIOLET)
    c.segment((g.x(1.28), g.y(0) + 0.16), (g.x(1.28), g.y(0) + 0.45), color=VIOLET, width=0.9)
    say(c, 1.55, 6.35, "people; each line is ten times the line below", pos="right", color=GREY)
