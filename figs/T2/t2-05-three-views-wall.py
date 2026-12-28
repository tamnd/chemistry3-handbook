"""T2, Chapter 5, fig:cnv-three-views-wall. Water past a warm wall: what you see, what the fluid does, what the thermometer says."""

from _t2 import HEAT, STILL, WATER, hatch, words
from _t2_05 import BACK, FILM_MODEL, eddy, graph, page, rect, stream, warm

from chb.figlib import FULL, figure


@figure("t2-05-three-views-wall", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a stream runs down past a plate, and a hand stays outside. What the fluid does: large eddies "
            "far from the wall, small ones near it and a quiet stripe at the wall. What the thermometer says: a curve that falls "
            "steeply in the first tenths of a millimetre and then stays low.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.0, "what you see"), (6.7, "what the fluid does"), (11.2, "what a thermometer says")):
        words(c, x, 7.0, name)
    # a warm plate in a channel
    rect(c, 0.55, 1.4, 3.45, 6.2, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
    hatch(c, 0.35, 1.4, 0.75, 6.2)
    for i, x in enumerate((1.15, 1.7, 2.25, 2.8, 3.25)):
        stream(c, (x, 5.9 - 0.12 * (i % 2)), (x, 1.75 + 0.12 * (i % 2)))
    words(c, 2.0, 0.8, "a warm wall, a stream", colour="ink")
    # eddies
    x = 4.95
    hatch(c, x - 0.3, 1.4, x, 6.2)
    rect(c, x, 1.4, 8.6, 6.2, colour=None, fill=WATER, k=0.9, width=0, layer=BACK)
    rect(c, x, 1.4, x + 0.3, 6.2, colour=None, fill=HEAT, k=0.75, width=0, layer=BACK)
    for r, dx, ys in ((0.13, 0.47, (1.75, 2.35, 2.9, 3.5, 4.1, 4.7, 5.3, 5.85)), (0.29, 1.0, (2.0, 2.95, 3.9, 4.85, 5.75)), (0.72, 2.4, (2.3, 3.95, 5.4))):
        for i, y in enumerate(ys):
            eddy(c, x + dx + (0.12 if i % 2 else 0), y, r, turn=1 if i % 2 else -1, start=i * 1.3, width=0.7 + 0.6 * r)
    c.segment((x + 0.15, 1.4), (x + 0.15, 1.2), color=STILL, width=0.6)
    words(c, x + 0.2, 0.8, "quiet", colour=STILL)
    words(c, 7.5, 0.8, "eddies", colour=WATER)
    # the curve
    g = graph(c, (10.0, 1.6, 12.9, 6.0), (0, 1.0), (0, 11), [0, 0.5, 1], [0, 5, 10], "distance in mm", "°C above the water", low=0.8, high=0.35)
    rect(c, 10.0, 1.6, g(FILM_MODEL, 0)[0], 6.0, colour=None, fill=HEAT, k=0.75, width=0, layer=BACK)
    c.path([g(s, 10 * warm(s)) for s in [k / 100 for k in range(0, 101, 2)]], color=HEAT, width=1.9)
