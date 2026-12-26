"""M1, Chapter 2, fig:gnt-column. The height of the water column against the molar mass. The still picture of height-of-the-column."""

from _m1_02 import CHAIN, FULL, GREY, SMALL, Graph, bold, dot, figure, height, logs, math, page, say, says


@figure("m1-02-height-of-the-column", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph with two logarithmic axes: the height of a column of water against the molar mass, for 10 grams in a litre. A straight line falls from 25 metres at 100 grams per mole to 2.5 millimetres at a million. Marks: sugar, 7.4 metres; "
            "chains of 22,800, 11 centimetres; chains of 225,000, 1.1 centimetres.")
def column(c):
    page(c, FULL, 3.0)
    g = Graph(c, (1.5, 1.05, 13.1, 6.75), (2, 6), (-3, 1.5))
    logs(g, "y", {-3: "1 mm", -2: "1 cm", -1: "10 cm", 0: "1 m", 1: "10 m"})
    logs(g, "x", {2: "100", 3: "1000", 4: "10,000", 5: "100,000", 6: "1,000,000"})
    g.names("molar mass in g/mol", "height of the water column")
    g.line([(2, math.log10(height(10, 100))), (6, math.log10(height(10, 1e6)))], CHAIN, 1.8)
    for m, ink, words, val in ((342.3, SMALL, "table sugar", "7.4 m"), (22_800, CHAIN, "22,800 g/mol", "11 cm"), (225_000, CHAIN, "225,000 g/mol", "1.1 cm")):
        x, y = g.x(math.log10(m)), g.y(math.log10(height(10, m)))
        dot(c, x, y, 0.12, ink)
        say(c, x + 0.25, y + 0.62, [bold(words), val], pos="right", color=ink)
    say(c, 1.75, 1.45, "10 g in a litre of water, 25 °C", pos="right", color=GREY)
    says(c, 13.1, 7.05, "computed")
