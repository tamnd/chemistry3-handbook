"""M3, Chapter 5, fig:idx-problem-oar. A shelf and an oar with their sections and with what is fixed."""

from _propmap import FULL, LOAD, METAL, WOOD, arrow, figure, page, say, tint


@figure("m3-05-problem-shelf-and-oar", size=(FULL, 2.4), kind="drawing",
        alt="Above, a shelf on two supports with a load in the middle, and its section, a flat rectangle whose width is fixed. Below, an oar: a long round shaft with a blade at the left and a hand at the right, held near the right end, and its section, a circle.")
def two(c):
    page(c, FULL, 2.4)
    c.rounded_rect(1.2, 4.3, 8.4, 4.55, 0.04, color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    for x in (1.6, 8.0):
        c.polygon([(x, 4.3), (x - 0.22, 3.9), (x + 0.22, 3.9)], color="ink", width=0.8, fill="white")
    arrow(c, (4.8, 5.6), (4.8, 4.6), LOAD, 2.0)
    say(c, 0.3, 5.5, "a shelf", pos="right")
    c.polygon([(9.6, 4.3), (12.2, 4.3), (12.2, 4.55), (9.6, 4.55)], color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    say(c, 10.9, 3.85, "section: depth fixed")
    say(c, 0.3, 2.9, "an oar", pos="right")
    c.rounded_rect(2.6, 1.72, 8.4, 1.9, 0.05, color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    c.rounded_rect(1.0, 1.55, 2.75, 2.07, 0.2, color=WOOD, width=1.0, fill=tint(WOOD, 0.75))
    c.circle((6.9, 1.6), 0.13, color=METAL, width=1.2, fill="white")
    arrow(c, (1.9, 0.6), (1.9, 1.5), LOAD, 2.0)
    say(c, 2.2, 0.75, "the water", pos="right", color=LOAD)
    arrow(c, (8.2, 0.75), (8.2, 1.68), LOAD, 2.0)
    say(c, 7.95, 0.75, "the hand", pos="left", color=LOAD)
    c.circle((10.9, 1.8), 0.33, color=WOOD, width=1.0, fill=tint(WOOD, 0.6))
    say(c, 10.9, 1.0, "section: round")
