"""T2, Chapter 3, fig:cdc-boundary-temperature. The boundary for skin of 33 °C on six things of 20 °C."""

from _t2_03 import CLOTH, FULL, GREY, HOLDS, SKIN, STEEL, WATER, WOOD, boundary, degrees, figure, graph, page, rect, says, words


@figure("t2-03-boundary-temperature", size=(FULL, 2.9), kind="graph",
        alt="Six columns between 20 and 33 degrees: aluminium 20.5, steel 21.4, glass 24.8, water 25.0, wood 28.6 and wool cloth 32.1. A dashed "
            "line at 33 degrees is the skin before the touch.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.2, 1.3, 13.0, 6.2), (0, 6), (18, 35), [], [20, 25, 30, 33], "", "temperature of the boundary in °C")
    c.segment(g(0, 33), g(6, 33), color=SKIN, width=1.4, dash="dashed")
    words(c, *g(0.05, 34), "skin before the touch: 33 °C", pos="right", colour=SKIN)
    c.segment(g(0, 20), g(6, 20), color=GREY, width=1.0)
    ink = {"aluminium": STEEL, "steel": STEEL, "glass": GREY, "water": WATER, "wood": WOOD, "wool cloth": CLOTH}
    for i, name in enumerate(HOLDS):
        t = boundary(name)
        rect(c, *g(i + 0.2, 20), *g(i + 0.8, t), colour=ink[name], fill=ink[name], k=0.5, width=1.0)
        words(c, *g(i + 0.5, t + 1.0 if t < 32 else 26), f"{t:.1f}")
        words(c, g(i + 0.5, 20)[0], 0.85, name)
    says(c, 13.2, 0.25, "computed")
