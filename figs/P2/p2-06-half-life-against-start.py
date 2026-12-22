"""P2, Chapter 6, fig:fas-half-life-against-start. The half-life against the start: it rises, stays level or falls."""

from _p2_06 import MARK

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-06-half-life-against-start", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the half-life against the concentration at the start, both relative to one mixture. For order "
            "0 the line rises, for order 1 it is level, for order 2 it falls. The three meet at the point one, one.")
def half_life(c):
    pl.plot_frame(c, 0, 4, 0, 3, x="", y="", xticks=range(5), yticks=range(4))
    xs = [0.02 * i for i in range(1, 201)]
    lines = ((0, lambda x: x, "#8A5A00", "dashed", (2.45, 2.45), "above left"),
             (1, lambda x: 1.0, MARK, "solid", (3.0, 1.0), "above"),
             (2, lambda x: 1 / x, "#7B2D8B", "dash dot", (2.4, 1 / 2.4), "above right"))
    for order, f, colour, dash, at, pos in lines:
        c.curve([(x, f(x)) for x in xs if f(x) <= 3], color=colour, dash=dash, width=1.4)
        c.text(at, f"order {order}", pos=pos, color=colour, gap=4)
    c.point((1, 1))
    c.text((2, -0.42), "concentration at the start, times that of the first mixture", pos="below")
    c.text((-0.1, 3.42), "half-life, times that of the first mixture", pos="right")
