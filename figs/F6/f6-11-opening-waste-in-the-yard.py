"""F6, Chapter 11, fig:irb-opening. Sacks of brown waste in a yard, and one white grain on black paper."""

from _f6_11 import FULL, GREY, INK, WOOD, arrow, box, figure, page, person, rect, sack, say, tint


@figure("f6-11-opening-waste-in-the-yard", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Left: a shed with a glass roof, and in the yard before it six sacks of brown waste. One is open. A person without a face stands beside them. An arrow with the words almost four years leads to the right. "
            "There one small white grain lies on a sheet of black paper.")
def opening(c):
    page(c, FULL, 2.4)
    rect(c, 0.05, 1.0, 8.6, 1.9, None, "#EDE7DA", 0)
    # the shed
    rect(c, 1.2, 1.9, 7.4, 4.6, WOOD, tint(WOOD, 0.75), 1.2)
    c.polygon([(0.8, 4.6), (7.8, 4.6), (6.9, 5.9), (1.7, 5.9)], color=GREY, fill="#DCEBF7", width=1.2)
    for k in range(1, 7):
        c.segment((0.8 + k, 4.6), (1.7 + 5.2 * k / 7, 5.9), color=GREY, width=0.7)
    for x in (2.0, 5.4):
        rect(c, x, 2.9, x + 1.2, 4.0, GREY, "#DCEBF7", 0.9)
        c.segment((x + 0.6, 2.9), (x + 0.6, 4.0), color=GREY, width=0.7)
    rect(c, 3.75, 1.9, 4.85, 4.0, WOOD, tint(WOOD, 0.45), 1.0)
    # the sacks
    for x, y in ((0.95, 1.35), (2.45, 1.35), (5.9, 1.35), (7.4, 1.35), (6.65, 1.05)):
        sack(c, x, y)
    c.path([(1.55, 1.05), (2.95, 1.05), (3.1, 1.45), (2.95, 2.35), (1.55, 2.35), (1.4, 1.45)], closed=True, color=WOOD, fill="#D9C3A0", width=1.2)
    c.polygon([(1.55, 2.35), (1.8, 2.62), (2.25, 2.78), (2.7, 2.62), (2.95, 2.35)], color=WOOD, fill="#7A4B22", width=1.0)
    person(c, 4.3, 1.05, INK, 1.9)
    say(c, 4.3, 0.5, "about a ton of brown waste")
    arrow(c, (8.85, 3.0), (10.0, 3.0), INK, 1.6)
    say(c, 9.4, 3.95, ["almost", "four years"], color=GREY)
    box(c, 10.25, 1.3, 13.35, 5.2, INK, "#1F2937", 1.0)
    c.polygon([(11.68, 3.2), (11.76, 3.42), (11.95, 3.4), (12.0, 3.22), (11.84, 3.1)], color="white", fill="white", width=0.6)
    say(c, 11.8, 0.72, ["a tenth of a gram", "of a white salt"])
