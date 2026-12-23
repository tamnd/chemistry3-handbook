"""E1, Chapter 4, fig:sun-again. A film on the skin over a day at the water: one layer, two layers, the towel, and new cream."""

from _e1_04 import BLUE, CREAM, CREAMFILL, GREY, SKIN, lines, page, quad, say, tint

from chb.figlib import BACK, FILL, FULL, MAIN, figure

PATCHES = ((0.0, 0.7), (1.0, 1.75), (2.1, 2.75))
W = 3.05


@figure("e1-04-two-hours-and-the-towel", size=(FULL, 2.3), kind="story",
        alt="Four pictures of skin from the side. One: the first layer of cream has bare places. Two: a second layer closes them. Three: a towel moves over the skin and has taken most of the film with it. "
            "Four: there is a new film.")
def story(c):
    page(c, FULL, 2.3)
    for k in range(4):
        x = 0.15 + 3.38 * k
        quad(c, x, 2.3, x + W, 5.3, fill="#FBFAF6", colour="muted", width=0.6, layer=BACK)
        quad(c, x, 2.3, x + W, 3.3, fill=SKIN, layer=BACK)
        say(c, x + 0.3, 5.0, str(k + 1), "mutedtext")
        if k < 3:
            c.arrow((x + W + 0.03, 3.8), (x + 3.35, 3.8), width=1.2)
        if k in (0, 1):
            for a, b in PATCHES:
                quad(c, x + 0.15 + a, 3.3, x + 0.15 + b, 3.55, fill=CREAMFILL, colour=CREAM, width=0.8, layer=FILL)
        if k == 1:
            for a, b in ((-0.1, 0.45), (0.6, 1.4), (1.6, 2.4), (2.6, 2.85)):
                quad(c, x + 0.15 + max(a, 0), 3.55 if a != 0.6 else 3.55, x + 0.15 + b, 3.8, fill=tint(CREAM, 0.55), colour=CREAM, width=0.8, layer=FILL)
            for a, b in ((0.7, 1.0), (1.75, 2.1)):
                quad(c, x + 0.15 + a, 3.3, x + 0.15 + b, 3.55, fill=tint(CREAM, 0.55), colour=CREAM, width=0.8, layer=FILL)
        if k == 3:
            quad(c, x + 0.15, 3.3, x + W - 0.15, 3.75, fill=CREAMFILL, colour=CREAM, width=0.8, layer=FILL)
    x = 0.15 + 3.38 * 2
    for a, b in ((0.2, 0.45), (2.3, 2.7)):
        quad(c, x + a, 3.3, x + b, 3.42, fill=CREAMFILL, colour=CREAM, width=0.8, layer=FILL)
    c.path([(x + 0.7, 3.45), (x + 2.0, 3.45), (x + 2.15, 4.3), (x + 1.8, 4.45), (x + 0.9, 4.3), (x + 0.6, 4.4)], closed=True, color=BLUE, width=1.2, fill=tint(BLUE, 0.8), layer=MAIN)
    for q in (0.95, 1.3, 1.65):
        c.circle((x + q, 3.6), 0.08, color=CREAM, width=0.7, fill=CREAMFILL, layer=MAIN)
    say(c, x + 1.36, 4.0, "towel")
    c.arrow((x + 0.7, 4.75), (x + 2.2, 4.75), color=GREY, width=1.2)
    for k, t in enumerate((("half an hour before:", "the first layer"), ("before you go out:", "the second layer"), ("water, sweat and", "a towel take it off"), ("again at once, and", "every two hours"))):
        lines(c, 0.15 + 3.38 * k + W / 2, 1.8, t)
    say(c, 6.8, 0.45, "the times are those of the NHS, page reviewed on 24 March 2026", "mutedtext")
