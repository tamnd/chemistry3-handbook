"""F6, Chapter 2, fig:alc-opening. A room in Alexandria about the year 300, as we imagine it: a furnace with a still, a book, and an
empty chair with a name."""

from _f6_02 import CLAY, FULL, GREY, W, WATER, WOOD, chair, figure, page, round_body, say, still, tint

JAR = ((0.05, 0.0), (0.42, 0.1), (0.55, 0.55), (0.3, 1.0), (0.2, 1.2), (0.28, 1.32))


@figure("f6-02-opening-room-in-alexandria", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A room without people. On the left a pot with a copper head sits in a furnace of bricks, and an arm leads down to a glass flask. In the middle an open book lies on a table under a window. "
            "On the right stands an empty chair with a card on which is written Maria. Three jars stand on a shelf.")
def room(c):
    page(c, FULL, 3.0)
    c.polygon([(0.15, 1.0), (W - 0.15, 1.0), (W - 0.15, 7.45), (0.15, 7.45)], color=None, fill="#F8F1E4")
    c.polygon([(0.15, 0.35), (W - 0.15, 0.35), (W - 0.15, 1.0), (0.15, 1.0)], color=None, fill="#E8D9BE")
    c.segment((0.15, 1.0), (W - 0.15, 1.0), color=WOOD, width=1.2)
    c.polygon([(6.4, 4.9), (8.5, 4.9), (8.5, 6.7), (6.4, 6.7)], color=WOOD, fill=tint(WATER, 0.8), width=1.6)     # the window
    c.polygon([(6.4, 4.9), (8.5, 4.9), (8.5, 5.25), (6.4, 5.25)], color=None, fill="#2F6F9F")
    c.polygon([(7.75, 5.25), (7.87, 5.25), (7.84, 6.05), (7.78, 6.05)], color=GREY, fill=tint(GREY, 0.5), width=0.5)
    c.segment((7.45, 4.9), (7.45, 6.7), color=WOOD, width=1.2)
    c.segment((9.6, 5.35), (12.9, 5.35), color=WOOD, width=3.0)                                               # the shelf
    for x, k in ((10.2, 0.55), (11.2, 0.75), (12.25, 0.65)):
        round_body(c, JAR, x, 5.4, 0.85 * k / 0.6 if k < 0.7 else 0.95, CLAY, k)
    still(c, 1.75, 1.0, 1.2)
    c.segment((6.3, 2.75), (9.0, 2.75), color=WOOD, width=3.4)                                               # the table
    for x in (6.55, 8.75):
        c.segment((x, 1.0), (x, 2.7), color=WOOD, width=2.6)
    c.polygon([(6.75, 2.86), (7.65, 2.96), (7.65, 3.6), (6.95, 3.5)], color=WOOD, fill="#FBF3DF", width=1.0)
    c.polygon([(8.55, 2.86), (7.65, 2.96), (7.65, 3.6), (8.35, 3.5)], color=WOOD, fill="#FBF3DF", width=1.0)
    for k in range(4):
        c.segment((7.0, 3.38 - 0.11 * k), (7.55, 3.45 - 0.11 * k), color=GREY, width=0.6)
        c.segment((7.75, 3.45 - 0.11 * k), (8.3, 3.38 - 0.11 * k), color=GREY, width=0.6)
    chair(c, 11.2, 1.0, 1.25, card="Maria")
    for x, words in ((1.75, "a furnace"), (4.95, "a vessel with an arm"), (7.65, "a book"), (11.2, "an empty chair")):
        say(c, x, 0.66, words)
