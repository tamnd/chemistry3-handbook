"""S1, Chapter 6, fig:flo-lab-bowl-steps-1. Steps 1 to 4 of the lab. The grandfather pours the water, and Sam has both feet on the floor."""

from _s1 import CM, MATERIALS, WATER, WATER_EDGE, Art, box, hand, jug, page, spoon, strip, tube
from _s1_06 import floats, room, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-lab-bowl-steps-1", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. One: the grandfather pours water from a jug into a clear bowl on a table, and Sam looks on. Two: Sam holds a wooden board in one hand and a metal spoon in the other hand over the table. Three: Sam puts a dot on his chart. Four: Sam lays the board on the water, and the grandfather stands beside him.")
def lab_bowl_steps_1(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM, first=1) + strip(c, 2, FULL, 1.76, first=3)

    _, g, x, y = room(c, boxes[0], right=(-2.6, 4.7))                                # 1: cold water, not deep
    with tub(c, x - 0.1, y, 0.95, 1.05, 0.45) as (top, _):
        Art(c).shape(tube([(x + 0.2, y + 1.55), (x + 0.12, y + 1.4), (x + 0.1, top)], 0.13, 0.1), WATER, WATER_EDGE, 0.8)
    jug(Art(c, (x + 1.0, y + 1.42), 0.4, turn=62, flip=True))
    hand(g, "grandfather", (-2.6, 4.7))
    m, _, x, y = room(c, boxes[1], left=(2.95, 3.9), first=(1.6, 3.2))              # 2: which is heavier?
    p = m.T([(1.6, 3.2), (2.95, 3.9)])
    Art(c, p[0]).made(box(-0.24, -0.6, 0.24, 0.62, 0.05), "wood", 90)
    spoon(Art(c, p[1] - (0.0, 0.22), 0.36), "metal")
    hand(m, "sam", (1.6, 3.2))
    hand(m, "sam", (2.95, 3.9))
    m, _, x, y = room(c, boxes[2], left=(2.35, 3.95))                                # 3: a dot on the chart
    q = Art(c, (x - 0.1, y + 0.02))
    q.shape([(-0.85, 0.0), (0.95, 0.0), (0.7, 0.62), (-0.6, 0.62)], "#FFFFFF", MATERIALS["paper"][1], 1.0)
    q.stroke([(0.05, 0.0), (0.05, 0.62)], MATERIALS["paper"][1], 0.9, soft=False)
    q.stroke([(-0.76, 0.22), (0.86, 0.22)], MATERIALS["paper"][1], 0.9, soft=False)
    q.stroke([(-0.68, 0.43), (0.77, 0.43)], MATERIALS["paper"][1], 0.9, soft=False)
    e = m.T((2.35, 3.95))[0]
    q.c.path([e + 0.35 * (e - (x - 0.5, y + 0.36)), (x - 0.5, y + 0.36)], color="#3E9B5B", width=4.5)
    hand(m, "sam", (2.35, 3.95))
    m, _, x, y = room(c, boxes[3], left=(2.9, 4.4))                                 # 4: lay it on the water
    with tub(c, x, y, 1.15, 1.05, 0.62) as (top, _):
        floats(c, "board", m.T((2.9, 4.4))[0][0] + 0.6, top, 0.42, deep=-0.4)
    hand(m, "sam", (2.9, 4.4))
