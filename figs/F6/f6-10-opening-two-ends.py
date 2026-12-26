"""F6, Chapter 10, fig:dye-opening. A room in the east of London and a field in Bengal, joined by a thread of colour."""

from _f6_10 import BLUE, FULL, GREY, INK, RICE, VIOLET, WOOD, bold, box, figure, math, page, person, plant, rect, say, tint


@figure("f6-10-opening-two-ends", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Left: a small room under a roof with a window, a table with three glass vessels and one person without a face. Right: a field with rows of green bushes and four people without faces in it. "
            "A thread runs from the table to the field, first violet and then blue. Under the room stands Easter 1856, one student. Under the field stands the same year, thousands of ryots.")
def two_ends(c):
    page(c, FULL, 3.0)
    # the room
    rect(c, 0.3, 1.35, 5.4, 5.2, GREY, "#FAFAF7", 1.2)
    c.polygon([(0.0, 5.2), (2.85, 7.2), (5.7, 5.2)], color=WOOD, fill=tint(WOOD, 0.6), width=1.4)
    box(c, 0.75, 3.35, 1.95, 4.65, GREY, "#DCEBF7", 1.0)
    c.segment((1.35, 3.35), (1.35, 4.65), color=GREY, width=0.9)
    c.segment((0.75, 4.0), (1.95, 4.0), color=GREY, width=0.9)
    person(c, 2.3, 2.62, INK, 1.25)
    rect(c, 1.5, 2.45, 5.15, 2.65, WOOD, tint(WOOD, 0.45), 1.0)
    for x in (1.7, 4.95):
        c.segment((x, 2.45), (x, 1.35), color=WOOD, width=2.6)
    c.circle((3.55, 2.98), 0.31, n=40, color=GREY, fill=tint("#3F2A1D", 0.25), width=1.0)
    rect(c, 3.46, 3.27, 3.64, 3.7, GREY, "white", 0.9)
    for x, colour in ((4.2, tint(VIOLET, 0.25)), (4.65, "white")):
        rect(c, x - 0.13, 2.67, x + 0.13, 3.45, GREY, colour, 0.9)
    # the field
    c.polygon([(7.5, 1.35), (13.3, 1.35), (13.3, 3.3), (7.5, 3.3)], color=None, fill=tint(RICE, 0.85))
    c.polygon([(7.5, 3.3), (13.3, 3.3), (13.3, 5.9), (7.5, 5.9)], color=None, fill="#EAF3FA")
    c.circle((12.2, 5.1), 0.42, n=40, color="#D9A514", fill="#F6D860", width=1.0)
    for x in (9.0, 10.2, 11.4, 12.6):
        person(c, x, 2.95, INK, 0.95)
    for j, y in enumerate((2.35, 1.5)):
        for k in range(8):
            plant(c, 7.85 + 0.7 * k + 0.2 * j, y, 0.85)
    rect(c, 7.5, 1.35, 13.3, 5.9, GREY, None, 1.2)
    # the thread
    pts = [(4.2 + (8.57 - 4.2) * t, 3.45 + 0.9 * math.sin(3.0 * math.pi * t) * (1 - 0.3 * t) - 0.5 * t) for t in [k / 60 for k in range(61)]]
    c.path(pts[:32], color=VIOLET, width=2.2)
    c.path(pts[31:], color=BLUE, width=2.2)
    say(c, 2.85, 0.85, bold("London, Easter 1856"), size="small")
    say(c, 2.85, 0.38, "one student, one room", color=GREY)
    say(c, 10.4, 0.85, bold("Bengal, the same year"), size="small")
    say(c, 10.4, 0.38, "ryots in a field of indigo", color=GREY)
    say(c, 9.0, 6.75, ["one thread:", "colour that is worth money"], color=GREY)
