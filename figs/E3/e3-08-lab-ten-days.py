"""E3, Chapter 8. Three samples of red-cabbage-ten-days, measured."""

from _e3_08 import BLUE, FULL, GREEN, RED, dashed, dot, figure, graph, math, page, table, words


@figure("e3-08-lab-ten-days", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The anthocyanins of three samples on a logarithmic scale at day 1, 5 and 10. A sample in ethanol at 4 degrees "
             "falls from 111 to 88, one in water at 4 degrees from 73 to 49, one in water at 25 degrees from 74 to 38. A dashed "
             "line joins the first and the last point of each. The middle point lies below the line in all three.")
def lab_ten_days(c):
    page(c, FULL, 2.9)
    rows = {r["sample"]: r for r in table("red-cabbage-ten-days", "amounts")}
    f = graph(c, (0, 10.5), (math.log10(30), math.log10(130)), (1.3, 1.15, 9.2, 6.2), (1, 5, 10), [math.log10(v) for v in (30, 50, 75, 100)], "day", "anthocyanins, log scale", yl=("30", "50", "75", "100"))
    for name, color, text in (("P1", GREEN, "P1: ethanol, 4 °C"), ("P9", BLUE, "P9: water, 4 °C"), ("P13", RED, "P13: water, 25 °C")):
        at = [(d, math.log10(rows[name][f"day_{d}"])) for d in (1, 5, 10)]
        dashed(c, f.P(at[0]), f.P(at[2]), color)
        for p in at:
            dot(c, f.P(p), "full", color)
        words(c, *f.P((10.7, at[2][1])), text, pos="right", color=color)
