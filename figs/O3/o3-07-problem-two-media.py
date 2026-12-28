"""O3, Chapter 7, fig:ham-problem-media. The logarithm of the rate constant itself in two mixtures at 25 °C."""

from _o3_07 import FULL, IN, IN_ACETONE_25, IN_ETHANOL_25, OUT, SIGMA_NAME, dot, figure, graph, lg, name, page, say, sigma


@figure("o3-07-problem-two-media", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The logarithm of k against sigma. Circles for ethanol with water: from minus 3.94 for para OCH3 over minus 3.23 for no guest to "
            "minus 2.32 for meta Cl. Squares for acetone with water, higher: from minus 2.94 for para CH3 over minus 2.54 for no guest to "
            "minus 0.61 for para NO2. No line is drawn.")
def two_media(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.1, 13.0, 6.75), (-0.35, 0.9), (-4.5, -0.3), SIGMA_NAME, r"$\lg k$, with $k$ in L/(mol s)", [-0.2, 0, 0.2, 0.4, 0.6, 0.8],
              [-4, -3, -2, -1], yd=0)
    sets = ((IN_ETHANOL_25, OUT, False, "ethanol with water", 2.35), (IN_ACETONE_25, IN, True, "acetone with water", 1.9))
    for table, colour, square, words, y in sets:
        for (p, g), k in table.items():
            if g != "NH2":
                dot(c, f, sigma(p, g), lg(k), name(p, g), ("above right" if g == "H" else "above") if square else "right" if g == "H" else "below right", colour=colour, square=square, gap=5, r=0.1)
        q = (8.6, y)
        if square:
            c.polygon([(q[0] - 0.1, y - 0.1), (q[0] + 0.1, y - 0.1), (q[0] + 0.1, y + 0.1), (q[0] - 0.1, y + 0.1)], fill=colour, color=colour, width=0.9)
        else:
            c.circle(q, 0.1, fill=colour, color=colour, width=0.9)
        say(c, 8.9, y, words, colour, "right")
