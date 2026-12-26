"""T2, Chapter 1, fig:stw-three-views-spreading. One hour after the start: the glass, forty walkers and the curve."""

from _t2 import GREY, MOLECULES, SUGAR, WATER, words
from _t2_01 import BACK, MARK, glass, graph, layer, math, page, random, reach, rect, steep, striped

from chb.figlib import FULL, figure


@figure("t2-01-three-views-spreading", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: stripes behind a glass with a narrow bent zone. What the molecules do: a crowd of dots that "
            "has spread a little over the line where the syrup ended. What the curve says: a steep fall at the start and a softer "
            "fall after one hour.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.2, "what you see"), (6.75, "what the molecules do"), (11.2, "what the curve says")):
        words(c, x, 7.0, name)
    striped(c, 1.15, 1.3, 2.1, 4.5, lambda v: 0.6 * math.tanh(steep(v / 1.5 / 100, 3600, 0.013) / 60), water=WATER)
    glass(c, 1.15, 1.3, 2.1, 4.85)
    words(c, 2.2, 0.75, "a bent zone")
    # the walkers: 26 mm of height on 4.5 cm
    rng = random.Random(4)
    rect(c, 4.9, 1.3, 8.6, 5.8, colour=GREY, fill=WATER, k=0.9, width=0.8, layer=BACK)
    up = lambda mm: 1.3 + 4.5 * mm / 26                                # noqa: E731
    for _ in range(150):
        z = abs(rng.uniform(0, 13) + rng.gauss(0, 1000 * reach(3600)))
        if z < 25.4:
            c.circle((rng.uniform(5.0, 8.5), max(up(z), 1.37)), 0.05, fill=MOLECULES, color=MOLECULES, width=0.3, layer=MARK)
    c.segment((4.7, up(13)), (8.8, up(13)), color=SUGAR, width=0.8, dash="dashed")
    words(c, 6.75, 0.75, "150 walkers, simulated")
    g = graph(c, (10.0, 1.3, 12.7, 5.8), (0, 1), (0, 26), [0, 1], [0, 10, 20], "share of the start", "height in mm", low=0.72)
    c.path([g(1, 0), g(1, 13), g(0, 13), g(0, 25)], color=GREY, width=1.0, dash="dashed")
    c.path([g(layer(z / 1000, 3600, 0.013), z) for z in [k * 0.2 for k in range(128)]], color=MOLECULES, width=1.8)
    words(c, *g(0.62, 21.5), "at first", colour="mutedtext")
    words(c, *g(0.62, 18.3), "after 1 h", colour=MOLECULES)
