"""T2, Chapter 3, fig:cdc-problem-three-walls. Three walls with three layers each and invented profiles."""

from _t2_03 import BACK, BRICK, FULL, GREY, HEAT, STEEL, STILL, degrees, figure, goes, graph, page, rect, says, words


@figure("t2-03-problem-three-walls", size=(FULL, 2.9), kind="graph",
        alt="Three graphs of the temperature in a wall of three layers. In wall A one straight line goes through all layers. In wall B the line goes from 20 to 18 to 6 to 2 degrees. "
            "In wall C the line of the middle layer is bent: it is steep on the left, where the heat comes in, and gentle on the right.")
def views(c):
    page(c, FULL, 2.9)
    bend = [(1 + u / 20, 17 - 14 * u / 20 + 6 * (u / 20) * (u / 20 - 1)) for u in range(21)]
    for i, (name, pts) in enumerate((("A", [(0, 20), (3, 2)]), ("B", [(0, 20), (1, 18), (2, 6), (3, 2)]), ("C", [(0, 20), *bend, (3, 2)]))):
        x = 1.0 + 4.35 * i
        g = graph(c, (x, 1.3, x + 3.45, 6.0), (0, 3), (0, 22), [], [0, 2, 6, 10, 18, 20] if name == "B" else [0, 10, 20], "", "", over=0.12)
        for a in range(3):
            rect(c, *g(a, 0), *g(a + 1, 22), colour=GREY, fill=(BRICK, STILL, STEEL)[a], k=0.88, width=0.7, layer=BACK)
        c.path([g(*p) for p in pts], color=HEAT, width=2.1)
        words(c, x + 1.72, 6.75, "wall " + name)
    words(c, 0.4, 0.7, "temperature in °C against the place, three layers of the same thickness", pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "invented")
