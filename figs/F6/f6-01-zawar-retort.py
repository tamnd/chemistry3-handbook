"""F6, Chapter 1, fig:fcm-retort. A closed vessel with a long neck that points down, whole and cut open, between a hot and a cool room.

This is the still picture. The moving one is interactive/fcm-zawar-retort. The form follows the words of the sources; the sizes are ours."""

from _f6_01 import BLACK, CLAY, FIRE, FULL, GREY, SOURCE, _f6_smooth, figure, page, random, say, tint

HALF = ((0.17, 0.35), (0.17, 2.5), (0.5, 2.95), (0.92, 3.55), (0.98, 4.2), (0.8, 4.95), (0.42, 5.45), (0.0, 5.6))


def body(c, x, cut):
    line = _f6_smooth(HALF)
    ring = [(x + u, y) for u, y in line] + [(x - u, y) for u, y in reversed(line)]
    c.polygon(ring, color=CLAY, fill=tint(CLAY, 0.5), width=1.3)
    if cut:
        inner = [(max(u - 0.1, 0.0), y - (0.12 if y > 5.2 else 0)) for u, y in line]
        c.polygon([(x + u, y) for u, y in inner] + [(x - u, y) for u, y in reversed(inner)], color=CLAY, fill="white", width=0.7)


@figure("f6-01-zawar-retort", size=(FULL, 2.9), aspect="auto", kind="apparatus",
        alt="Two pictures of the same clay vessel. It stands on its long neck, which goes down through a plate with a hole. Above the plate is the hot room, below it the cool room. On the left the "
            "vessel is whole. On the right it is cut open: ore with charcoal fills the body, a vapour goes down through the neck, and drops of metal fall into a dish.")
def retort(c):
    page(c, FULL, 2.9)
    for x, cut in ((3.0, False), (8.0, True)):
        c.polygon([(x - 2.0, 2.45), (x + 2.0, 2.45), (x + 2.0, 6.2), (x - 2.0, 6.2)], color=None, fill=tint(FIRE, 0.86))
        c.polygon([(x - 2.0, 0.2), (x + 2.0, 0.2), (x + 2.0, 2.1), (x - 2.0, 2.1)], color=None, fill=tint(SOURCE, 0.92))
        for a, b in ((-2.0, -0.22), (0.22, 2.0)):
            c.polygon([(x + a, 2.1), (x + b, 2.1), (x + b, 2.45), (x + a, 2.45)], color=CLAY, fill=tint(CLAY, 0.25), width=0.8)
        body(c, x, cut)
        say(c, x, 6.75, "cut open" if cut else "whole")
        if cut:
            rnd = random.Random(3)
            for k in range(60):
                u, v = rnd.uniform(-0.75, 0.75), rnd.uniform(3.3, 5.1)
                if (u / 0.8) ** 2 + ((v - 4.2) / 1.05) ** 2 < 0.9:
                    c.circle((x + u, v), 0.09, n=10, color=None, fill=BLACK if k % 3 == 0 else "#A8A29E")
            c.arrow((x, 3.05), (x, 1.35), color=FIRE, width=1.4)
            c.polygon([(x - 0.6, 0.62), (x + 0.6, 0.62), (x + 0.4, 0.3), (x - 0.4, 0.3)], color=CLAY, fill=tint(CLAY, 0.6), width=0.9)
            for v in (1.02, 0.78):
                c.circle((x, v), 0.07, n=16, color=GREY, fill="#D5DAE1", width=0.8)
    say(c, 0.1, 4.6, ["hot", "room"], pos="right", color=FIRE)
    say(c, 0.1, 1.4, ["cool", "room"], pos="right", color=SOURCE)
    for y, a, words, colour in ((4.9, 0.55, ["closed, with", "ore and charcoal"], "ink"), (3.55, 0.02, ["the vapour has", "one way only: down"], FIRE),
                                (0.95, 0.08, ["cool: the vapour", "turns to metal"], SOURCE)):
        target = {4.9: 4.6, 3.55: 2.75, 0.95: 0.98}[y]
        c.path([(8.0 + a, target), (10.35, y)], color=GREY, width=0.8)
        say(c, 10.45, y + 0.21, words, pos="right", color=colour)
