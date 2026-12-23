"""S1, Chapter 6, fig:flo-lab-bowl-steps-2. Steps 5 to 8 of the lab. The grandfather lowers the stone and empties the bowl."""

from _s1 import CM, MATERIALS, Art, hand, jug, page, strip
from _s1_06 import floats, lie, room, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-lab-bowl-steps-2", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. Five: Sam looks through the side of the bowl. The board lies at the top of the water. Six: Sam puts a dot on his chart. Seven: the grandfather holds a large stone in both hands over the bowl. Eight: the grandfather takes the water out of the bowl with a jug.")
def lab_bowl_steps_2(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM, first=5) + strip(c, 2, FULL, 1.76, first=7)

    _, _, x, y = room(c, boxes[0])                                                   # 5: where is it now?
    with tub(c, x, y, 1.15, 1.05, 0.62) as (top, _):
        floats(c, "board", x, top, 0.42)
    m, _, x, y = room(c, boxes[1], left=(2.35, 3.95))                                # 6: a dot for what he saw
    q = Art(c, (x - 0.1, y + 0.02))
    q.shape([(-0.85, 0.0), (0.95, 0.0), (0.7, 0.62), (-0.6, 0.62)], "#FFFFFF", MATERIALS["paper"][1], 1.0)
    q.stroke([(0.05, 0.0), (0.05, 0.62)], MATERIALS["paper"][1], 0.9, soft=False)
    q.stroke([(-0.76, 0.22), (0.86, 0.22)], MATERIALS["paper"][1], 0.9, soft=False)
    q.stroke([(-0.68, 0.43), (0.77, 0.43)], MATERIALS["paper"][1], 0.9, soft=False)
    q.dot((-0.35, 0.53), 0.07, "#3E9B5B")
    e = m.T((2.35, 3.95))[0]
    q.c.path([e + 0.35 * (e - (x - 0.42, y + 0.56)), (x - 0.42, y + 0.56)], color="#3E9B5B", width=4.5)
    hand(m, "sam", (2.35, 3.95))
    _, g, x, y = room(c, boxes[2], right=(-2.95, 4.2), second=(-1.55, 4.2))           # 7: the stone is for the grown-up
    with tub(c, x + 0.45, y, 1.15, 1.05, 0.62):
        pass
    e = g.T([(-1.55, 4.2), (-2.95, 4.2)])
    lie(c, "stone", (e[:, 0].mean(), e[0][1] - 0.28), 0.4)
    for h in ((-1.55, 4.2), (-2.95, 4.2)):
        hand(g, "grandfather", h)
    _, g, x, y = room(c, boxes[3], right=(-2.0, 3.5))                                # 8: out with the water
    with tub(c, x - 0.1, y, 1.15, 1.05, 0.3):
        jug(Art(c, (x + 0.22, y + 0.32), 0.42, flip=True))
    hand(g, "grandfather", (-2.0, 3.5))
