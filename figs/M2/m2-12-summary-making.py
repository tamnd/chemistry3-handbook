"""The chapter in six small pictures."""

from _m2_making import *


@figure("m2-12-summary-making", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Six panels. Allowed: two levels, the lower one for the product. The product is the wall: a layer between two blocks. The root of time: a curve that gets flatter. Mix before it is solid: two kinds of small particles, well mixed. A medium for one crystal: a crystal in a liquid. Keep the frame: layers with guests between them.")
def summary(c):
    page(c, FULL, 3.3)
    X, Y = (2.3, 6.8, 11.3), (6.1, 2.1)
    for x in (4.55, 9.05):
        c.segment((x, 0.3), (x, 8.2), color=SOFT, width=0.8)
    c.segment((0.3, 4.2), (13.3, 4.2), color=SOFT, width=0.8)
    titles = ("allowed", "the product is the wall", "the root of time", "mix before it is solid", "a medium for one crystal", "keep the frame")
    for (x, y), t in zip([(a, b) for b in Y for a in X], titles, strict=True):
        words(c, x, y - 1.55, t, colour="mutedtext")
    x, y = X[0], Y[0]
    c.segment((x - 1.6, y + 1.2), (x - 0.4, y + 1.2), color=MGO, width=2.6)
    c.segment((x + 0.4, y - 0.5), (x + 1.6, y - 0.5), color=SPI, width=2.6)
    c.segment((x - 0.4, y + 1.2), (x + 1.0, y + 1.2), color=GREY, width=0.8, dash="dashed")
    c.arrow((x + 1.0, y + 1.2), (x + 1.0, y - 0.35), color="ink", width=1.5)
    x = X[1]
    block(c, x - 1.8, y - 0.7, x - 0.5, y + 1.3, MGO)
    block(c, x - 0.5, y - 0.7, x + 0.5, y + 1.3, SPI, 0.6)
    block(c, x + 0.5, y - 0.7, x + 1.8, y + 1.3, ALO)
    c.arrow((x - 0.35, y + 0.7), (x + 0.35, y + 0.7), color=POS, width=1.6)
    c.arrow((x + 0.35, y - 0.1), (x - 0.35, y - 0.1), color=OTHER, width=1.6)
    x = X[2]
    c.path([(x - 1.6, y + 1.5), (x - 1.6, y - 0.8), (x + 1.6, y - 0.8)], color=EDGE, width=1.1)
    c.path([(x - 1.6 + 3.1 * (k / 40) ** 2, y - 0.8 + 2.0 * k / 40) for k in range(41)], color=TEAL, width=2.3)
    x, y = X[0], Y[1]
    rnd = random.Random(6)
    for i in range(8):
        for j in range(5):
            ink = (AMBER, BLUE)[rnd.random() < 0.5]
            c.circle((x - 1.4 + 0.4 * i + 0.05 * rnd.uniform(-1, 1), y - 0.6 + 0.4 * j + 0.05 * rnd.uniform(-1, 1)), 0.13, fill=tint(ink, 0.3), color=ink, width=0.6)
    x = X[1]
    c.polygon([(x - 1.5, y - 0.8), (x + 1.5, y - 0.8), (x + 1.5, y + 1.0), (x - 1.5, y + 1.0)], fill=tint(AMBER, 0.86), color=tint(AMBER, 0.86), width=0.4)
    c.path([(x - 1.5, y + 1.4), (x - 1.5, y - 0.83), (x + 1.5, y - 0.83), (x + 1.5, y + 1.4)], color=EDGE, width=1.6)
    octahedron(c, x, y + 0.1, 0.72, ROSE)
    x = X[2]
    for j in range(4):
        c.segment((x - 1.5, y - 0.65 + 0.6 * j), (x + 1.5, y - 0.65 + 0.6 * j), color=TEAL, width=3.4)
        if j < 3:
            for i in range(5):
                c.circle((x - 1.2 + 0.6 * i, y - 0.35 + 0.6 * j), 0.13, fill=tint(OTHER, 0.55), color=OTHER, width=0.7)
