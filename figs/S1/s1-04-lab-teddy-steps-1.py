"""S1, Chapter 4, fig:wet-teddy-steps-1. Steps 1 to 4 of the lab. The grandfather pours the water, and Mai has both feet on the floor."""

from _s1 import CM, WATER, WATER_EDGE, Art, drop, flat, hand, jug, page, strip, towel, tube
from _s1_04 import cup, pouring, room, sleeve, test

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-lab-teddy-steps-1", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. One: the grandfather pours water from a jug into three equal cups on a table, and Mai looks on. Two: Mai lays a piece of white kitchen paper in a sieve on a yellow bowl, and the grandfather stands beside her. Three: a hand gives one wooden spoon of water to the middle of the paper. Four: Mai looks at the bowl under the sieve.")
def lab_teddy_steps_1(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM) + strip(c, 2, FULL, 1.76, first=3)
    _, g, x, y = room(c, boxes[0], right=(-2.7, 4.95), towelled=False)               # 1: three cups with the same water
    for k in range(3):
        cup(c, x - 0.8 + 0.72 * k, y, 0.4, water=k < 2)
    q = Art(c, (x + 0.98, y + 0.86), 0.4, turn=62, flip=True)
    Art(c).shape(tube([(x + 0.08, y + 0.95), (x - 0.02, y + 0.85), (x - 0.06, y + 0.42)], 0.13, 0.1), WATER, WATER_EDGE, 0.8)
    jug(q)
    hand(g, "grandfather", (-2.7, 4.95))
    m, _, x, y = room(c, boxes[1], left=(2.6, 4.75))                                 # 2: the paper goes into the sieve
    test(Art(c, (x, y), 0.62), None)
    flat(Art(c, (x - 0.32, y + 1.12)), "kitchen paper", 0.72)
    hand(m, "mai", (2.6, 4.75))
    x0, y0, x1, _ = boxes[2]                                                         # 3: one spoon, in the middle
    towel(Art(c, (x0 + 2.75, y0 + 0.5)), 1.75)
    test(Art(c, (x0 + 2.75, y0 + 0.5), 1.25), "kitchen paper")
    end = pouring(c, (x0 + 2.75, y0 + 3.15), (x0 + 2.75, y0 + 2.0), 0.4, turn=100, flip=False)
    sleeve(c, boxes[2], (x1 + 0.4, y0 + 2.0), (end[0] + 0.1, end[1] - 0.05), 0.75, 0.6)
    Art(c).dot(end, 0.36, "#F4CFA6", "#2B2B33", 1.1)
    _, _, x, y = room(c, boxes[3])                                                   # 4: does it drip?
    test(Art(c, (x, y), 0.68), "kitchen paper")
    drop(Art(c), (x, y + 0.17), 0.1)
