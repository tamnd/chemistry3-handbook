"""M1, Chapter 3, fig:avg-mix-moves. Both averages of a mixture against the share of the short chains. The still picture of mix-two-samples."""

from _m1_03 import FULL, GREY, MASS, NUM, Graph, averages, bold, figure, mark, page, say, says

SHORT, LONG = 10_000, 100_000


def mix(w):
    """Both averages when the share w of the mass is in the short chains."""
    return averages([(w / SHORT, SHORT), ((1 - w) / LONG, LONG)])[:2]


assert [round(v, -2) for v in mix(0.10)] == [52_600, 91_000] and [round(v, -1) for v in mix(0.5)] == [18_180, 55_000]


@figure("m1-03-mix-two-samples", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph of the two averages against the share of the short chains in percent of the mass. The mass average falls on a straight line from 100,000 to 10,000 grams per mole. The number average falls steeply at the beginning, to 52,600 at "
            "10 percent, and ends at 10,000 too.")
def mixing(c):
    page(c, FULL, 2.85)
    g = Graph(c, (1.75, 1.05, 13.1, 6.45), (0, 100), (0, 105))
    g.frame([(0, "0"), (20, "20,000"), (40, "40,000"), (60, "60,000"), (80, "80,000"), (100, "100,000")], [0, 20, 40, 60, 80, 100])
    g.names("short chains, percent of the mass", "average molar mass in g/mol")
    g.rule(10, GREY, 100, "dashed", 0.9)
    for k, ink in ((1, MASS), (0, NUM)):
        g.line([(w / 2, mix(w / 200)[k] / 1000) for w in range(201)], ink, 2.0)
    mark(c, g.x(10), g.y(mix(0.1)[1] / 1000), "w")
    mark(c, g.x(10), g.y(mix(0.1)[0] / 1000), "n")
    say(c, g.x(10) + 0.3, g.y(94), "91,000", pos="right", color=MASS)
    say(c, g.x(10) + 0.3, g.y(56), "52,600", pos="right", color=NUM)
    say(c, g.x(58), g.y(66), bold("mass average"), pos="right", color=MASS)
    say(c, g.x(30), g.y(13), bold("number average"), pos="right", color=NUM)
    says(c, 13.1, 6.75, "computed")
