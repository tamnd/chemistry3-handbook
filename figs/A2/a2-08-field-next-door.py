"""A2, Chapter 8, fig:cpl-field. The strip with the eighth question, and one signal as a door between two houses."""

from _a2_08 import FULL, PROTON, STRUT, WIDE, bars, figure, listener, neighbour, page, strip


@figure("a2-08-field-next-door", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="On top the strip of the fourteen questions, with who lives next door in colour. Below, a house with one blue ring, a wall, and a house with "
            "two coins that carry arrows; an arrow leads on to a comb of three lines, low, high, low.")
def field(c):
    page(c, FULL, 2.6)
    strip(c, 0, WIDE, 6.55, 8)
    for x in (0.6, 3.75):
        c.path([(x, 0.35), (x, 2.3), (x + 1.35, 3.1), (x + 2.7, 2.3), (x + 2.7, 0.35), (x, 0.35)], color="ink", width=1.2)
    listener(c, 1.95, 1.55, 0.36)
    neighbour(c, 4.55, 1.55, True, 0.36)
    neighbour(c, 5.65, 1.55, False, 0.36)
    c.text((1.95, 0.72), STRUT + "here")
    c.text((5.1, 0.72), STRUT + "next door")
    c.arrow((6.9, 1.55), (8.4, 1.55), color="ink", width=1.4)
    c.segment((9.2, 0.45), (12.2, 0.45), color="ink", width=0.7)
    bars(c, 9.9, 0.8, 0.45, (1, 2, 1), 2.1, PROTON, 2.6)
    c.text((11.95, 2.2), STRUT + "two", color=PROTON, pos="right", gap=0)
    c.text((11.95, 1.75), STRUT + "of them", color=PROTON, pos="right", gap=0)
