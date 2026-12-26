"""O3, Chapter 5, fig:hid-first-milliseconds. The two starts lie ten milliseconds apart, the mean life of a pair."""

from _o3 import GREY, MODELS, STRUT
from _o3_05 import SAME, dead_end, graph, model, page, tag, way

from chb.figlib import FULL, figure


@figure("o3-05-first-milliseconds-differ", size=(FULL, 2.35), kind="graph",
        alt="Product against time from 0 to 20 milliseconds. The line of model A starts flat and lags behind. The line of model B starts steep and runs ahead. Later both have the same slope, and they lie 10 milliseconds apart.")
def views(c):
    page(c, FULL, 2.35)
    f = graph(c, (1.4, 1.35, 9.4, 4.85), (-5, 20), (0, 2.6), "time, ms", r"product, percent of A", (-5, 0, 5, 10, 15, 20), (0, 0.5, 1.0, 1.5, 2.0, 2.5),
              None, ["0", "0.5", "1.0", "1.5", "2.0", "2.5"])
    f.curve(([5, 20], [0, 100 * SAME * 0.015]), color=GREY, width=0.8, dash="dotted")
    f.curve(([-5, 20], [0, 100 * SAME * 0.025]), color=GREY, width=0.8, dash="dotted")
    c.segment(tuple(f(0, 0)), tuple(f(0, 2.6)), color=GREY, width=0.8)
    f.curve(lambda t: 100 * way(t / 1000), 0, 20, color=MODELS["A"], width=1.6)
    f.curve(lambda t: 100 * dead_end(t / 1000), 0, 20, color=MODELS["B"], width=1.6, dash="dashed")
    y = f(0, 0.12)[1]
    c.arrow((f(-4.6, 0)[0], y), (f(4.9, 0)[0], y), color="ink", width=0.8, both=True)
    c.text(tuple(f(-3.0, 0.52)), STRUT + "10 ms")
    for t, v in (("B", 2.5), ("A", 1.5)):
        tag(c, t, 9.95, f(0, v)[1])
        c.text((10.35, f(0, v)[1]), STRUT + (r"2.5\,\% at 20 ms" if t == "B" else r"1.5\,\% at 20 ms"), pos="right", gap=0)
    model(c, 13.3, 0.25)
