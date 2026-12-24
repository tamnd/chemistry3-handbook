"""A2, Chapter 13, fig:wrg-look-here. Eight deviations of suspect B; two of them stand out."""

from _a2_13 import B, DEV_B, FULL, STEEL, Graph, figure, page


@figure("a2-13-look-here-first", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Eight bars for the carbon atoms 1 to 8, up for too high and down for too low: 0.9, minus 1.1, 7.4, minus 1.8, 0.7, "
            "minus 8.2, 1.3 and minus 0.4. The bars 3 and 6 are dark and long, the six others are pale and short.")
def look_here_first(c):
    page(c, FULL, 2.35)
    g = Graph(c, (1.5, 12.9, 1.15, 5.3), (0.4, 8.6), (-10, 10), range(1, 9), (-10, -5, 0, 5, 10), "number of the carbon atom", "computed less measured, in ppm", foot=0)
    for k, d in enumerate(DEV_B):
        g.bar(k + 1, d, B if abs(d) > 5 else STEEL, 0.6)
