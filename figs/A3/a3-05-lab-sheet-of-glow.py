"""A3, Chapter 5, fig:glw-lab-sheet. An empty sheet for the lab: what is missing against the concentration."""

from _a3_05 import BACK, DISTURB, FULL, GREY, graph, page, words

from chb.figlib import figure


@figure("a3-05-lab-sheet-of-glow", size=(FULL, 3.3), kind="graph",
        alt="An empty sheet of squares. The flat axis is the concentration from 0 to 10 milligrams in a litre, the upright "
            "axis is what is missing from the line, from 0 to 20 percent. A broken orange line stands at 5 percent.")
def fig(c):
    page(c, FULL, 3.3)
    f = graph(c, (1.4, 1.4, 12.9, 7.2), (0, 10), (0, 20), tuple(range(11)), (0, 5, 10, 15, 20), "concentration / (mg/L)", "missing from the line / \\%", grid=False)
    for i in range(21):
        c.segment(f(i / 2, 0), f(i / 2, 20), color=GREY, width=0.35 if i % 2 else 0.6, layer=BACK)
        c.segment(f(0, i), f(10, i), color=GREY, width=0.35 if i % 5 else 0.6, layer=BACK)
    c.segment(f(0, 5), f(10, 5), color=DISTURB, width=1.8, dash="dashed")
    words(c, 12.9, 7.6, "broken line: 5 \\%", pos="left", color=DISTURB)
