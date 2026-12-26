"""P6, Chapter 8, fig:qui-lab-cup. A cup with full salt water, a box with cold salt, a thermometer and a spoon."""

from _p6_08 import FULL, GREY, MANY, SMALL, WAY, arrow, page, places, rect, tint, words

from chb.figlib import figure


@figure("p6-08-lab-salt-in-brine", size=(FULL, 3.2), kind="apparatus",
        alt="In the middle a cup with salt water, 200 grams at 22 degrees, with a thermometer. At the left a closed box with white grains, "
        "100 grams at 5 degrees, and an arrow to the cup. At the right a spoon. A label says: lab, do not drink.")
def f(c):
    page(c, FULL, 3.2)
    c.segment((0.3, 1.2), (13.1, 1.2), color=GREY, width=1.6)
    # the box with the salt
    rect(c, 0.9, 1.25, 4.1, 2.9, color="ink", width=1.2)
    rect(c, 0.8, 2.9, 4.2, 3.2, color="ink", fill=GREY, k=0.6, width=1.0)
    for x, y in places(5, 60, 1.05, 1.38, 3.95, 2.3, 0.16):
        rect(c, x - 0.06, y - 0.06, x + 0.06, y + 0.06, color=GREY, fill="ink", k=0.95, width=0.5)
    words(c, 2.5, 0.75, "dry salt, 100 g", color=MANY)
    words(c, 2.5, 0.3, "5 °C, from the refrigerator", size=SMALL, color=MANY)
    # the cup
    x0, x1 = 6.0, 9.2
    c.path([(x0 + 0.12, 4.2), (x0 + 0.40, 1.3), (x1 - 0.40, 1.3), (x1 - 0.12, 4.2)], closed=True, color=WAY, width=0.8, fill=tint(WAY, 0.85))
    c.path([(x0, 5.4), (x0 + 0.4, 1.25), (x1 - 0.4, 1.25), (x1, 5.4)], width=1.6)
    words(c, 7.6, 0.75, "full salt water, 200 g", color=WAY)
    words(c, 7.6, 0.3, "22 °C, as warm as the room", size=SMALL, color=WAY)
    rect(c, 6.75, 1.7, 7.95, 3.2, color="ink", fill="ink", k=1.0, width=0.8)
    for y, s in ((2.9, "lab,"), (2.45, "do not"), (2.0, "drink")):
        words(c, 7.35, y, s, size=SMALL)
    # the thermometer
    c.segment((8.45, 2.1), (8.95, 7.2), color="ink", width=4.2)
    c.segment((8.45, 2.1), (8.95, 7.2), color="white", width=2.6)
    c.segment((8.45, 2.1), (8.75, 5.1), color=MANY, width=1.2)
    c.circle((8.44, 2.0), 0.13, color="ink", fill=tint(MANY, 0.3), width=0.8)
    words(c, 9.25, 6.7, "thermometer", pos="right", size=SMALL)
    # the spoon
    c.segment((11.0, 1.36), (12.4, 1.36), color="ink", width=2.2)
    c.path(
        [(10.1, 1.42), (10.35, 1.27), (10.85, 1.27), (11.05, 1.40), (10.8, 1.52), (10.35, 1.52)],
        closed=True,
        color="ink",
        width=1.0,
        fill=tint(GREY, 0.7),
    )
    words(c, 11.3, 0.75, "a spoon to stir", size=SMALL)
    arrow(c, (3.4, 3.6), (6.3, 5.75), color=MANY, width=1.8)
    words(c, 3.6, 5.3, "pour", color=MANY)
