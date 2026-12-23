"""S14, Chapter 1, fig:tie-lab-graph. The empty graph for the lab, with one invented run."""

from _s14_01 import MARK, page

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

INVENTED = ((0, 7), (1, 5), (2, 4), (4, 2), (6, 1), (8, 1))


@figure("s14-01-lab-clips-against-sheets", size=(WIDE, 2.35), kind="graph",
        alt="A graph with the number of sheets from 0 to 10 along the lower axis and the clips in the chain from 0 to 8 on the other. Six crosses, marked as "
            "invented, fall from 7 clips without paper to 1 with 8 sheets, fast at first and slowly later.")
def graph(c):
    page(c, WIDE, 2.35)
    f = ph.Frame(c, (0, 10), (0, 8), box=(1.2, 0.9, 9.6, 5.5))
    f.axes(r"\text{sheets of paper}", r"\text{clips in the chain}", "", "", xticks=range(0, 11, 2), yticks=range(0, 9, 2))
    for x, y in INVENTED:
        p = f(x, y)
        for s in (-1, 1):
            c.segment((p[0] - 0.11, p[1] - 0.11 * s), (p[0] + 0.11, p[1] + 0.11 * s), color=MARK, width=1.5)
    c.text(f(4.6, 5.6), "one invented run,", pos="right", color="mutedtext")
    c.text(f(4.6, 4.8), "to show the form", pos="right", color="mutedtext")
