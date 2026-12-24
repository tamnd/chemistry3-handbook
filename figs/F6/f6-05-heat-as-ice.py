"""F6, Chapter 5, fig:tpo-heat-as-ice. Two heats and two waters: the outer ice stops the heat of the room, the inner ice takes the heat of the cage."""

from _f6_05 import FIRE, GLASS, GREY, INK, METAL, SOURCE, STONE, WATER, box, figure, page, say, tint


def trough(c, x, half, top, low, colour):
    """A vessel with a wall, full of ice."""
    line = [(x - half, top), (x - half, low), (x + half, low), (x + half, top)]
    c.polygon(line, color=None, fill=tint(colour, 0.55 if colour == STONE else 0.4))
    c.path(line, color=METAL, width=2.0)


def drops(c, x, y):
    for k in range(2):
        c.circle((x, y - 0.2 * k), 0.06, n=16, color=WATER, fill=WATER)


@figure("f6-05-heat-as-ice", size=(4.5, 2.75), aspect="auto", kind="drawing",
        alt="A cut through the machine. Orange arrows from the room at both sides end in the outer grey ice, whose water runs out "
            "at the side and is not counted. Orange arrows from the cage in the middle end in the inner blue ice, whose water runs "
            "down into a vessel and is weighed.")
def heat_as_ice(c):
    page(c, 4.5, 2.75)
    X = 5.7
    trough(c, X, 2.85, 6.4, 1.9, STONE)
    trough(c, X, 1.75, 6.4, 2.65, WATER)
    box(c, X - 0.7, 3.6, X + 0.7, 6.4, "#FFF7ED", INK, 1.0)
    say(c, X, 5.55, "cage")
    for y in (4.2, 4.85):
        for s in (-1, 1):
            c.arrow((X + s * 0.35, y), (X + s * 1.25, y), color=FIRE, width=1.8)
            c.arrow((X + s * 4.0, y), (X + s * 2.3, y), color=FIRE, width=1.8)
    say(c, 0.7, 5.95, ["heat of", "the room"], color=FIRE)
    say(c, X + 5.0, 5.95, ["heat of", "the room"], color=FIRE)
    say(c, X - 2.3, 6.05, "guard")
    say(c, X + 2.3, 6.05, "guard")
    c.path([(X - 2.35, 1.9), (X - 2.35, 1.35)], color=METAL, width=3.2)
    drops(c, X - 2.35, 1.2)
    say(c, X - 2.9, 0.62, ["runs away,", "not counted"], pos="left", color=GREY)
    c.path([(X, 2.65), (X, 1.75)], color=METAL, width=3.2)
    drops(c, X, 1.6)
    c.path([(X - 0.6, 1.05), (X - 0.6, 0.25), (X + 0.6, 0.25), (X + 0.6, 1.05)], color=GLASS, width=1.5)
    box(c, X - 0.56, 0.29, X + 0.56, 0.75, tint(WATER, 0.3))
    say(c, X + 0.95, 0.62, "this water is weighed", pos="right", color=SOURCE)
