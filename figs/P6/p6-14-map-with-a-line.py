"""P6, Chapter 14, fig:top-map-line. The map of three hydrogen atoms from P4 with the line across the pass."""

from _p6_14 import ENERGY, FULL, graph, line, MARK, page, SMALL, the_map, TOP_AT, WAY, words

from chb.figlib import figure


@figure("p6-14-map-with-a-line", size=(FULL, 3.4), kind="map",
        alt="A square map with the distances a and b from 50 to 260 picometres and lines of equal energy. A valley runs to the right "
        "and one upwards. They meet at a bend, and a bold red line on the diagonal crosses the way there.")
def f(c):
    page(c, FULL, 3.4)
    g = graph(c, (3.4, 1.35, 10.0, 7.95), (50, 260), (50, 260), (50, 100, 150, 200, 250), (50, 100, 150, 200, 250), "", "")
    words(c, 6.7, 0.55, "distance $a$ in pm")
    words(c, 3.2, 8.35, "distance $b$ in pm", pos="right")
    the_map(c, g)
    line(c, g(58, 58), g(150, 150), width=3.0)
    x, y = g(TOP_AT, TOP_AT)
    c.circle((x, y), 0.13, color=ENERGY, width=1.4, fill="white", layer=MARK)
    way = (225, 76), (150, 77), (118, 81), (102, 86), (86, 102), (81, 118), (77, 150), (76, 225)
    c.path([g(*q) for q in way], color=WAY, width=2.0, arrow="->", smooth=True)
    words(c, 10.25, g(0, 76)[1], "start: H + H$_2$", pos="right", color=WAY)
    words(c, 3.55, g(0, 245)[1], "end", pos="right", color=WAY)
    words(c, *g(157, 143), "the line", pos="right", color=ENERGY)
    words(c, 10.25, 6.2, "lines: equal energy", pos="right", size=SMALL, color="#8A6D3B")
    words(c, 10.25, 5.75, "5 to 400 kJ/mol", pos="right", size=SMALL, color="#8A6D3B")
