"""F6, Chapter 1, fig:fcm-furnace. A furnace in a cut, as an idea: no measures, no find."""

from _f6_01 import BLACK, CLAY, COPPER, FIRE, FULL, GREEN, GREY, SOURCE, figure, flames, lump, page, random, say, tint

LEFT = ((3.55, 0.7), (4.0, 0.7), (4.35, 5.6), (3.95, 5.6))
RIGHT = tuple((13.46 - x - 0.0, y) for x, y in LEFT)


@figure("f6-01-furnace-cut", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A clay furnace cut open. Pieces of ore and charcoal go in at the top, and hot gases leave there. A little air comes in through a pipe low on the left. "
            "At the bottom lies the copper with the slag on it. The wall keeps the heat in and the air out.")
def furnace(c):
    page(c, FULL, 2.7)
    c.polygon([(0, 0.15), (13.46, 0.15), (13.46, 0.7), (0, 0.7)], color=None, fill="#EFE6D8")
    for side in (LEFT, RIGHT):
        c.polygon(list(side), color=CLAY, fill=tint(CLAY, 0.5), width=1.1)
    c.polygon([(4.0, 0.7), (9.46, 0.7), (9.42, 1.12), (4.04, 1.12)], color=COPPER, fill=tint(COPPER, 0.3), width=0.8)
    c.polygon([(4.04, 1.12), (9.42, 1.12), (9.36, 1.72), (4.1, 1.72)], color=BLACK, fill=tint(BLACK, 0.45), width=0.8)
    flames(c, 4.3, 9.15, 1.74, h=0.75, n=8)
    rnd = random.Random(12)
    for r in range(5):
        for k in range(8):
            green = (3 * r + 5 * k) % 4 == 0
            lump(c, 4.68 + 0.585 * k + 0.12 * rnd.random(), 2.78 + 0.56 * r + 0.08 * rnd.random(), 0.27, GREEN if green else BLACK, seed=10 * r + k, k=0.2 if green else 0.35)
    c.polygon([(2.3, 2.35), (4.4, 1.95), (4.4, 2.2), (2.3, 2.75)], color=CLAY, fill=tint(CLAY, 0.7), width=1.0)
    c.arrow((1.2, 2.75), (2.2, 2.57), color=SOURCE, width=1.6)
    say(c, 0.15, 3.35, "a little air", pos="right", color=SOURCE)
    c.arrow((5.4, 6.5), (5.4, 5.75), color="ink", width=1.6)
    say(c, 5.2, 6.4, "ore and charcoal go in", pos="left")
    c.arrow((8.1, 5.75), (8.1, 6.6), color=FIRE, width=1.6)
    say(c, 8.35, 6.4, "hot gases go out", pos="right", color=FIRE)
    say(c, 10.15, 4.6, "wall of clay:", pos="right", color="#8A4B2F")
    say(c, 10.15, 4.18, ["heat stays in,", "air stays out"], pos="right", color="#8A4B2F")
    for y, a, t, col in ((2.35, 1.45, "slag, swims on top", BLACK), (1.55, 0.92, "copper", COPPER)):
        c.path([(9.15, a), (10.05, y)], color=GREY, width=0.8)
        say(c, 10.15, y, t, pos="right", color=col)
