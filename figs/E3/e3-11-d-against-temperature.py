"""E3, Chapter 11, fig:hur-d-against-temperature. The ten measured D values in curd and two fitted lines."""

from _e3_11 import COMPUTED, CURD, FULL, SUGAR, curd_line, dot, figure, graph, math, page, words


@figure("e3-11-d-against-temperature", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="D in minutes on a scale with powers of ten against the temperature from 45 to 75 degrees. Five dots for Salmonella fall from "
            "92 to 0.80 minutes and five for Listeria from 96 to 0.90 minutes. A straight line runs through each set.")
def d_against_t(c):
    page(c, FULL, 2.85)
    f = graph(c, (45, 75), (-1, 2.3), (1.3, 1.3, 9.6, 6.2), [45, 50, 55, 60, 65, 70, 75], [-1, 0, 1, 2], "temperature in °C", "$D$ in minutes", yl=["0.1", "1", "10", "100"])
    for name, color, y in (("Salmonella", COMPUTED, 3.6), ("Listeria", SUGAR, 5.0)):
        a, b = curd_line(name)
        f.trace([46, 74], [a * 46 + b, a * 74 + b], color, 1.6)
        for t, d in CURD[name].items():
            dot(c, f.P((t, math.log10(d))), "full", color)
        dot(c, (10.1, y), "full", color)
        words(c, 10.35, y, rf"\textit{{{name}}}", pos="right", color=color)
        words(c, 10.35, y - 0.5, rf"$z = {-1 / a:.1f}$ °C", pos="right")
    words(c, 10.0, 2.1, "one $z$ further:", pos="right", color="mutedtext")
    words(c, 10.0, 1.6, "a tenth of $D$", pos="right", color="mutedtext")
