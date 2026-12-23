"""A2, Chapter 5, fig:ifr-look-here. One bond as two balls and a spring."""

from _a2_05 import FULL, INFRARED, WIDTH, ball, page, spring, text

from chb.figlib import figure

H = 1.75


@figure("a2-05-look-here-first", size=(FULL, H), kind="drawing",
        alt="Two balls, C and O, with a spring between them. An arrow at the spring says: stiffer, faster. An arrow at a ball says: heavier, slower.")
def look(c):
    page(c, FULL, H)
    y, a, b = 1.75, 4.2, 9.2
    spring(c, a, b, y, 1500, coils=9, color=INFRARED)
    ball(c, a, y, "C", 0.62)
    ball(c, b, y, "O", 0.68)
    c.arrow((a - 0.5, 2.85), (a - 1.5, 2.85), both=True, width=1.0) if False else c.arrow((a - 0.55, 2.8), (a + 0.55, 2.8), both=True, width=1.0)
    c.arrow((b - 0.55, 2.8), (b + 0.55, 2.8), both=True, width=1.0)
    text(c, (a + b) / 2, 2.95, "a stiffer spring", color=INFRARED, size="small")
    text(c, (a + b) / 2, 2.5, "swings faster", color=INFRARED, size="small")
    text(c, b + 2.4, y + 0.2, "a heavier ball", size="small")
    text(c, b + 2.4, y - 0.25, "makes it slower", size="small")
    text(c, a - 2.4, y, "one bond", size="small")
    text(c, WIDTH / 2, 0.4, "How fast it swings is its note.", size="small")
