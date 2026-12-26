"""O3, Chapter 5, fig:hid-order-along-the-bend. The order in B falls from one to zero."""

from _o3 import GREY, STRUT
from _o3_05 import dots, graph, lg, model, order, page

from chb.figlib import FULL, figure


@figure("o3-05-order-along-the-bend", size=(FULL, 2.15), kind="graph",
        alt="A curve that falls from 1 to near 0 against the concentration of B on a logarithmic axis. It is 0.5 at 0.050 mol per litre.")
def views(c):
    page(c, FULL, 2.15)
    f = graph(c, (1.5, 1.3, 10.4, 4.45), (-3, 0), (0, 1), r"$[\mathrm{B}]$, mol/L", "order in B, and share of A that is free", (-3, -2, -1, 0),
              (0, 0.25, 0.5, 0.75, 1.0), ["0.001", "0.01", "0.1", "1"], ["0", "0.25", "0.50", "0.75", "1.00"], grid=False)
    f.curve(lambda u: order(10 ** u), -3, 0, color="ink", width=1.6)
    u = lg(0.05)
    c.segment(tuple(f(-3, 0.5)), tuple(f(u, 0.5)), color=GREY, width=0.8, dash="dashed")
    c.segment(tuple(f(u, 0.5)), tuple(f(u, 0)), color=GREY, width=0.8, dash="dashed")
    dots(c, f, [u], [0.5], hollow=True)
    c.text(tuple(f(u + 0.08, 0.56)), STRUT + "half point: order one half", pos="right")
    c.text(tuple(f(-2.95, 0.70)), STRUT + "the A wait for a B", pos="right", color="mutedtext")
    c.text(tuple(f(-0.02, 0.40)), STRUT + "the A wait for time", pos="left", color="mutedtext")
    model(c, 13.3, 0.25)
