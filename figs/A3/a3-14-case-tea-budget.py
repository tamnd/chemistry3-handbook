"""A3, Chapter 14: case tea budget."""

from _a3_14 import ANALYTE, DISTURB, METAL, RIGHT, Graph, hatch, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-case-tea-budget", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars of errors in percent. Volume of the cup 1, small part 1, line of standards 2, area 1, and from one cup to the "
            "next 12.7. Below stand two totals: 2.6 percent for this cup, and 9.4 percent for the mean of two cups.")
def case_tea_budget(c):
    page(c, FULL, 2.6)
    g = Graph(c, (0, 14), (0, 7.6), (4.6, 1.25, 8.4, 5.0), [0, 5, 10], [], "error, percent", "")
    for y, t, v, colour in ((7.0, "volume of the cup", 1, ANALYTE), (6.1, "small part", 1, ANALYTE), (5.2, "line of standards", 2, ANALYTE), (4.3, "area", 1, ANALYTE), (3.4, "from cup to cup", 12.7, DISTURB),
                            (1.8, "total for this cup", 2.6, RIGHT), (0.8, "total for two cups", 9.4, RIGHT)):
        a, b = g(0, y - 0.3), g(v, y + 0.3)
        if colour == DISTURB:
            hatch(c, *a, *b)
        else:
            rect(c, *a, *b, tint(colour, 0.5), colour)
        words(c, 4.4, g(0, y)[1], t, pos="left")
        words(c, b[0] + 0.12, g(0, y)[1], f"{v}", pos="right")
    c.segment(g(0, 2.6), g(14, 2.6), color=METAL, width=0.6, dash="dashed")
    words(c, 9.3, 5.7, "a model", "mutedtext", "right")
