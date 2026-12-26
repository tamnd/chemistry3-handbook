"""T2, Chapter 7, fig:hxr-slide-to-the-pinch. The two curves for a smallest step of 20 K. On screen the interactive hxr-slide-to-the-pinch."""

from _t2_07 import BACK, COLD, FULL, HEAT, arrow, cascade, composite, figure, graph, page, rect, says, words


@figure("t2-07-hxr-slide-to-the-pinch", size=(FULL, 3.4), kind="graph",
        alt="A red curve of the hot streams from 30 to 180 degrees and below it a blue curve of the cold streams from 20 to 140 degrees, moved 105 kilowatts to the right. They come closest at "
            "100 and 80 degrees. On the left 105 kilowatts must be cooled, on the right 35 kilowatts must be heated.")
def views(c):
    page(c, FULL, 3.4)
    heating, cooling, at = cascade(20)
    g = graph(c, (1.5, 1.5, 12.9, 7.3), (0, 600), (0, 200), [0, 100, 200, 300, 400, 500, 600], [0, 50, 100, 150, 200], "heat in kW", "°C")
    hot = composite("hot")
    cold = [(q + cooling, t) for q, t in composite("cold")]
    rect(c, *g(0, 0), *g(cooling, 200), colour=None, fill=COLD, k=0.88, width=0, layer=BACK)
    rect(c, *g(540, 0), *g(540 + heating, 200), colour=None, fill=HEAT, k=0.85, width=0, layer=BACK)
    c.path([g(*p) for p in hot], color=HEAT, width=2.6)
    c.path([g(*p) for p in cold], color=COLD, width=2.6)
    q = 45 + 4.5 * (at - 60)
    c.arrow(g(q, at), g(q, at - 20), color="ink", width=1.0, both=True)
    words(c, g(q, 0)[0] + 0.25, g(0, 62)[1], "20 K, the pinch", pos="right")
    words(c, *g(cooling / 2, 178), ["cool", f"{cooling:.0f} kW"], colour=COLD)
    words(c, *g(557, 55), ["heat", f"{heating:.0f} kW"], colour=HEAT)
    words(c, *g(330, 140), "hot streams", colour=HEAT, pos="left")
    words(c, *g(400, 95), "cold streams", colour=COLD, pos="right")
    says(c, 13.2, 0.2, "computed")
