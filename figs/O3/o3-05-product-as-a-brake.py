"""O3, Chapter 5, fig:hid-product-as-a-brake. A run that brakes itself with its own chloride, beside a plain first-order run."""

from _o3 import GREY, OUT, STRUT
from _o3_05 import LOAD, graph, lg, math, np, own_brake, page

from chb.figlib import FULL, figure


@figure("o3-05-product-as-a-brake", size=(FULL, 2.25), kind="graph",
        alt="What is left against k1 times time. A dashed straight line is a plain first-order run. The full curve starts with the same slope and then bends upwards.")
def views(c):
    page(c, FULL, 2.25)
    f = graph(c, (1.5, 1.3, 9.6, 4.7), (0, 6.5), (lg(0.08), 0), r"$k_1t$", "part of the chloride that is left", range(7), (-1, lg(0.25), lg(0.5), 0), None,
              ["0.10", "0.25", "0.50", "1"])
    xs = np.linspace(1, 0.0862, 200)
    f.curve(([own_brake(x, LOAD) for x in xs], np.log10(xs)), color=OUT, width=1.6)
    f.curve(([0, math.log(1 / 0.08)], [0, lg(0.08)]), color=GREY, width=1.2, dash="dashed")
    for x in (0.9, 0.75, 0.5, 0.25, 0.1):
        c.circle(tuple(f(own_brake(x, LOAD), lg(x))), 0.08, fill="white", color=OUT, width=1.0)
    c.text(tuple(f(3.4, lg(0.34))), STRUT + "its own chloride brakes it", pos="right", color=OUT)
    c.text(tuple(f(0.12, lg(0.105))), STRUT + "first order", pos="right", color="mutedtext")
    for y, a, b in ((4.3, "left", "times"), (3.8, "0.5", "0.69 and 1.2"), (3.3, "0.1", "2.3 and 6.0")):
        c.text((10.2, y), STRUT + a, pos="center")
        c.text((11.95, y), STRUT + (r"$k_1t$" if b == "times" else b), pos="center")
    c.segment((9.85, 4.05), (13.1, 4.05), color=GREY, width=0.7)
