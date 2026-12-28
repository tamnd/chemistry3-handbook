"""T2, Chapter 7, fig:hxr-three-views-exchanger. What you see, what happens at one plate, and the two lines along the way."""

from _t2_07 import BACK, COLD, FULL, HEAT, STEEL, arrow, figure, flux, graph, lines, page, rect, words


@figure("t2-07-three-views-exchanger", size=(FULL, 2.9), kind="three-views",
        alt="Three pictures. Left: a pack of plates in a frame with four pipes. Middle: one steel plate with a hot stream going down and a cold stream going up, and heat crossing "
            "from one to the other. Right: two parallel falling lines, the temperatures of the hot and the cold stream along the wall.")
def views(c):
    page(c, FULL, 2.9)
    for x, t in ((2.2, "what you see"), (6.7, "at one plate"), (11.2, "along the way")):
        words(c, x, 6.9, t)
    rect(c, 0.6, 1.6, 0.95, 6.1, colour=STEEL, fill=STEEL, k=0.4)
    rect(c, 3.35, 1.6, 3.7, 6.1, colour=STEEL, fill=STEEL, k=0.4)
    for i in range(12):
        a = 1.0 + 0.196 * i
        rect(c, a, 1.95, a + 0.13, 5.75, colour=STEEL, fill=STEEL, k=0.7, width=0.6)
    for y, ink, inward in ((5.3, HEAT, True), (2.4, HEAT, False), (3.1, COLD, True), (4.6, COLD, False)):
        side = -1 if ink == HEAT else 1
        p, q = ((0.6, y), (0.02, y)) if side < 0 else ((3.7, y), (4.28, y))
        arrow(c, *((q, p) if inward else (p, q)), ink, 2.4)
    words(c, 2.15, 1.0, "a pack of plates", colour="mutedtext")
    rect(c, 5.3, 1.6, 6.55, 6.1, colour=None, fill=HEAT, k=0.85, width=0, layer=BACK)
    rect(c, 6.75, 1.6, 8.0, 6.1, colour=None, fill=COLD, k=0.85, width=0, layer=BACK)
    rect(c, 6.55, 1.6, 6.75, 6.1, colour=STEEL, fill=STEEL, k=0.4, width=0.6)
    arrow(c, (5.65, 5.7), (5.65, 2.0), HEAT)
    arrow(c, (7.65, 2.0), (7.65, 5.7), COLD)
    for y in (2.6, 3.85, 5.1):
        flux(c, (5.95, y), (7.4, y), "heat")
    words(c, 6.65, 1.0, "heat crosses, milk does not", colour="mutedtext")
    g = graph(c, (9.6, 1.6, 13.1, 5.7), (0, 1), (0, 80), [], [0, 40, 80], "along the wall", "°C", low=0.6)
    lines(c, g, [(i / 50, 74 - 63 * i / 50, 67 - 63 * i / 50) for i in range(51)])
    words(c, 11.3, 4.6, "hot", colour=HEAT, pos="right")
    words(c, 10.2, 3.3, "cold", colour=COLD, pos="right")
