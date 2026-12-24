"""F6, Chapter 5, fig:tpo-ice-machine. The ice machine cut open, as a body of revolution seen a little from the top. The moving figure tpo-ice-machine turns it."""

import random

from _f6_05 import GLASS, INK, METAL, STONE, WATER, WOOD, box, dot, figure, math, page, say, tint

X, TILT = 5.6, 0.32                                               # the middle line, and how far one looks into the vessel from the top
OUTER, INNER, CAGE = 2.45, 1.5, 0.62                              # the radius of each space
assert OUTER > INNER > CAGE


def body(half, fill, color, width, c):
    """The cut face of a round space from the right half of its outline."""
    line = [(X - r, z) for r, z in half] + [(X + r, z) for r, z in reversed(half)]
    c.polygon(line, color=None, fill=fill)
    if color:
        c.path([(X - r, z) for r, z in half], color=color, width=width)
        c.path([(X + r, z) for r, z in half], color=color, width=width)


def lumps(c, far, near, low, high, colour):
    """Edges of broken ice between two radii, on both sides."""
    rnd = random.Random(int(100 * far))
    for s in (-1, 1):
        for k in range(int((high - low) / 0.36)):
            for u in (near + 0.24 * (far - near), near + 0.74 * (far - near)):
                x, y, r = X + s * (u + rnd.uniform(-0.05, 0.05)), low + 0.18 + 0.36 * k + rnd.uniform(-0.04, 0.04), rnd.uniform(0.12, 0.17)
                c.polygon([(x + r * math.cos(t + 0.3 * rnd.random()), y + r * math.sin(t + 0.3 * rnd.random())) for t in (0.4, 1.6, 2.9, 4.1, 5.3)],
                          color=colour, fill=tint(colour, 0.7), width=0.6)


@figure("f6-05-ice-machine-3d", size=(4.77, 3.35), aspect="auto", kind="apparatus",
        alt="A round vessel on three legs, cut open at the front. In the middle hangs a cage of wire. Around it lies blue ice, and "
            "around this, behind a wall, grey ice. The inner space ends at the bottom in a pipe with a tap over a jar. The outer "
            "space has a tap at the side.")
def ice_machine_3d(c):
    page(c, 4.77, 3.35)
    # the back halves of the spaces, from the outside to the inside
    for r, top, fill in ((OUTER, 7.0, tint(METAL, 0.75)), (INNER, 6.85, tint(METAL, 0.85))):
        c.polygon([(X + r * math.cos(a), top + TILT * r * math.sin(a)) for a in [math.pi * k / 40 for k in range(41)]], color=METAL, fill=fill, width=1.2)
    for s in (-1, 1):
        c.segment((X + 2.05 * s, 3.2), (X + 2.35 * s, 0.35), color=WOOD, width=3.4)
    c.segment((X + 0.75, 2.2), (X + 0.75, 0.75), color=tint(WOOD, 0.35), width=2.6)
    # the cut: the outer ice, the wall, the inner ice, the wall, the room of the cage
    body([(OUTER, 6.95), (OUTER, 3.75), (0.55, 2.25), (0.16, 2.25), (0.16, 2.0)], "white", METAL, 1.8, c)
    body([(OUTER - 0.1, 6.75), (OUTER - 0.1, 3.8), (0.5, 2.36), (0.2, 2.36)], tint(STONE, 0.45), None, 0, c)
    body([(INNER, 6.95), (INNER, 4.15), (0.16, 3.1), (0.16, 1.35)], "white", METAL, 1.6, c)
    body([(INNER - 0.1, 6.75), (INNER - 0.1, 4.2), (0.12, 3.25), (0.1, 3.2)], tint(WATER, 0.35), None, 0, c)
    lumps(c, OUTER - 0.12, INNER + 0.1, 4.35, 6.65, STONE)
    lumps(c, INNER - 0.12, CAGE + 0.08, 4.35, 6.65, WATER)
    body([(CAGE, 6.85), (CAGE, 4.55)], "#FFF7ED", None, 0, c)
    for k in range(9):                                            # the wires of the cage
        u = CAGE * (-1 + k / 4)
        c.segment((X + u, 4.55), (X + u, 6.85), color=INK, width=0.5)
    for k in range(9):
        v = 4.55 + 2.3 * k / 8
        c.segment((X - CAGE, v), (X + CAGE, v), color=INK, width=0.5)
    c.polygon([(X + CAGE * math.cos(a), 6.85 + TILT * CAGE * math.sin(a)) for a in [math.pi * k / 20 for k in range(41)]], color=INK, fill="#FFF7ED", width=0.9)
    # the two taps and the jar
    c.path([(X - 1.62, 3.05), (X - 2.75, 2.75), (X - 2.75, 2.45)], color=METAL, width=3.2)
    c.segment((X - 2.3, 2.6), (X - 2.3, 3.2), color=INK, width=1.6)
    c.segment((X - 0.32, 1.65), (X + 0.32, 1.65), color=INK, width=1.8)
    c.path([(X - 0.45, 1.05), (X - 0.45, 0.3), (X + 0.45, 0.3), (X + 0.45, 1.05)], color=GLASS, width=1.4)
    box(c, X - 0.42, 0.33, X + 0.42, 0.62, tint(WATER, 0.3))
    # the words
    for words, y, x in ((["the cage"], 6.1, X + 0.35), (["inner ice"], 5.35, X + 1.05), (["outer ice"], 4.6, X + 1.95)):
        c.segment((x, y), (9.0, y), color=INK, width=0.6)
        dot(c, x, y, "computed", r=0.05)
        say(c, 9.1, y, words, pos="right", size="normalsize")
    say(c, 9.1, 1.65, ["the tap of", "the inner ice"], pos="right", lead=0.48)
    c.segment((X + 0.4, 1.65), (9.0, 1.65), color=INK, width=0.6)
    say(c, 0.15, 3.6, ["the tap of", "the outer ice"], pos="right", lead=0.48)
