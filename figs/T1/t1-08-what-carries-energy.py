"""T1, Chapter 8, Section 1. Four ways for energy across the line: stream, wall, shaft, cable. A machine that warms milk."""

from _t1 import ENERGY, MASS, arrow, dotted_box, page, tint, words
from _t1_08 import METAL, motor, rect

from chb.figlib import FULL, figure

H = 2.7
MILK = "#E9E2CC"


@figure("t1-08-what-carries-energy", size=(FULL, H), kind="apparatus",
        alt="A vessel with milk and a dotted line round it. Milk flows in on the left and out on the right: the stream brings kilograms and kilojoules. Heat goes in through the hot wall at the bottom. A shaft with a stirrer comes in through the lid. A cable goes to a small heater inside. The last three bring kilojoules only.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 5.0, 8.6, 1.75, 4.35
    rect(c, x0, y0, x1, y1, width=1.4, fill="white")
    rect(c, x0 + 0.03, y0 + 0.03, x1 - 0.03, y0 + 1.95, colour=None, fill=MILK)
    c.segment((x0, y0 + 1.95), (x1, y0 + 1.95), width=0.7)
    dotted_box(c, x0 - 0.45, y0 - 0.4, x1 + 0.45, y1 + 0.4)
    # the stream
    arrow(c, [(2.7, 3.2), (x0, 3.2)], "mass", width=1.6)
    arrow(c, [(x1, 3.2), (10.9, 3.2)], "mass", width=1.6)
    words(c, 2.55, 3.2, ["a stream", "of milk"], pos="left", colour=MASS)
    words(c, 11.05, 3.2, ["the same", "stream"], pos="right", colour=MASS)
    # the wall
    for x in (6.0, 6.8, 7.6):
        arrow(c, [(x, 0.75), (x, y0)], "energy")
    words(c, 6.8, 0.4, "heat through the wall", colour=ENERGY)
    # the shaft
    c.segment((6.2, 2.25), (6.2, 5.35), width=2.2)
    c.path([(5.75, 2.1), (6.65, 2.4), (6.65, 2.1), (5.75, 2.4)], closed=True, width=1.0, fill=tint(METAL, 0.3))
    motor(c, 6.2, 5.65, 0.33)
    words(c, 5.7, 5.65, "work through a shaft", pos="left", colour=ENERGY)
    # the cable
    c.path([(11.9, 5.6), (8.0, 5.6), (8.0, 2.95)], width=1.5)
    c.path([(8.0, 2.95), (7.75, 2.8), (8.25, 2.65), (7.75, 2.5), (8.25, 2.35), (8.0, 2.2)], width=1.5, color=ENERGY)
    rect(c, 11.9, 5.45, 12.15, 5.75, fill=tint(METAL, 0.3))
    for d in (-0.07, 0.07):
        c.segment((12.15, 5.6 + d), (12.33, 5.6 + d), width=1.2)
    words(c, 10.0, 6.0, "work through a cable", colour=ENERGY)
    words(c, 1.55, 1.05, ["blue-grey: kilograms", "and kilojoules"], colour=MASS)
    words(c, 11.75, 1.05, ["red: kilojoules", "only"], colour=ENERGY)
