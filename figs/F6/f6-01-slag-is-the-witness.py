"""F6, Chapter 1, fig:fcm-slag. The knife travels and the slag stays."""

from _f6_01 import BLACK, CLAY, COPPER, FIRE, FULL, GREY, SOURCE, figure, flames, lump, page, say, tint


def knife(c, x, y, s=1.0, colour=COPPER):
    c.polygon([(x - 0.75 * s, y), (x + 0.2 * s, y), (x + 0.2 * s, y + 0.26 * s), (x - 0.45 * s, y + 0.26 * s)], color=colour, fill=tint(colour, 0.3), width=0.9)
    c.rounded_rect(x + 0.2 * s, y - 0.02 * s, x + 0.8 * s, y + 0.2 * s, 0.05, color="#7C5A3A", fill=tint("#7C5A3A", 0.4), width=0.9)


@figure("f6-01-slag-is-the-witness", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="From a furnace two ways go out. The upper one: a knife is sold, goes over the sea in a ship, is melted again with other things, and is found at a place with a question "
            "mark. The lower one: the slag stays beside the furnace in layers, and stays there until today.")
def slag(c):
    page(c, FULL, 2.6)
    c.polygon([(0.4, 2.2), (2.3, 2.2), (2.0, 4.1), (0.7, 4.1)], color=CLAY, fill=tint(CLAY, 0.5), width=1.2)
    flames(c, 0.85, 1.85, 4.1, h=0.7, n=3)
    say(c, 1.35, 3.1, "furnace")
    c.path([(2.35, 3.5), (3.0, 4.6), (3.6, 4.85)], color=COPPER, width=1.8, arrow="->")
    c.path([(2.35, 2.6), (3.0, 1.6), (3.6, 1.35)], color=BLACK, width=1.8, arrow="->")
    y = 4.75
    knife(c, 4.6, y)
    say(c, 4.6, y - 0.55, "sold")
    c.polygon([(6.35, y + 0.15), (8.05, y + 0.15), (7.75, y - 0.2), (6.65, y - 0.2)], color="#7C5A3A", fill=tint("#7C5A3A", 0.4), width=1.0)
    c.segment((7.2, y + 0.15), (7.2, y + 1.3), color="#7C5A3A", width=1.4)
    c.polygon([(7.27, y + 0.35), (7.95, y + 0.4), (7.27, y + 1.25)], color=GREY, fill=tint(GREY, 0.8), width=0.8)
    knife(c, 6.85, y + 0.25, 0.45)
    say(c, 7.2, y - 0.55, "over the sea")
    c.polygon([(9.2, y + 0.55), (10.4, y + 0.55), (10.15, y - 0.05), (9.45, y - 0.05)], color=CLAY, fill=tint(FIRE, 0.45), width=1.1)
    knife(c, 9.65, y + 0.75, 0.5)
    c.circle((10.15, y + 0.9), 0.13, color=COPPER, width=1.8)
    say(c, 9.8, y - 0.55, "melted again")
    say(c, 12.45, y + 0.3, "?", size="Huge", color=COPPER)
    say(c, 12.45, y - 0.55, "found")
    for a, b in ((5.55, 6.2), (8.2, 9.0), (10.65, 11.7)):
        c.arrow((a, y + 0.1), (b, y + 0.1), color=COPPER, width=1.4)
    for r in range(4):
        half = 1.9 - 0.36 * r
        c.polygon([(5.75 - half - 0.18, 0.78 + 0.36 * r), (5.75 + half + 0.18, 0.78 + 0.36 * r), (5.75 + half, 1.0 + 0.36 * r), (5.75 - half, 1.0 + 0.36 * r)], color=None,
                  fill=tint(BLACK, 0.8))
        for k in range(int(half * 2 / 0.42)):
            lump(c, 5.75 - half + 0.3 + 0.42 * k, 1.0 + 0.36 * r, 0.2, BLACK, seed=7 * r + k, k=0.35)
    say(c, 5.75, 0.35, "the slag lies in layers, with charcoal between them")
    c.arrow((8.0, 1.35), (11.7, 1.35), color=BLACK, width=1.4)
    say(c, 9.85, 1.7, "it stays where it fell")
    say(c, 12.45, 1.35, "still there", color=SOURCE)
    c.segment((3.6, 0.72), (13.3, 0.72), color="light", width=0.8)
    c.segment((3.6, 3.2), (13.3, 3.2), color="light", width=0.8)
