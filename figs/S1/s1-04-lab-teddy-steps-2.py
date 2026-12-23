"""S1, Chapter 4, fig:wet-teddy-steps-2. Steps 5 to 8 of the lab. The grandfather empties the bowl and lays the plastic sheet."""

from _s1 import CM, INK, WATER, WATER_EDGE, Art, bowl, box, flat, hand, page, person, strip, towel, tube
from _s1_04 import pouring, room, sleeve, spoons, test

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-04-lab-teddy-steps-2", size=(FULL, 3.52), kind="apparatus",
        alt="Four numbered pictures. Five: one more spoon of water goes on the kitchen paper, and drops fall into the bowl. Six: a hand colours the second of ten drawn spoons with a pencil. Seven: the grandfather pours the water of the bowl into a sink, and Mai looks on. Eight: the grandfather lays a red plastic sheet in the sieve, and Mai stands beside the table.")
def lab_teddy_steps_2(c):
    page(c, FULL, 3.52)
    boxes = strip(c, 2, FULL, 1.76, y0=1.76 * CM, first=5) + strip(c, 2, FULL, 1.76, first=7)
    x0, y0, x1, _ = boxes[0]                                                         # 5: one more spoon, and it drips
    towel(Art(c, (x0 + 2.75, y0 + 0.5)), 1.75)
    test(Art(c, (x0 + 2.75, y0 + 0.5), 1.25), "kitchen paper", 3, 0.2)
    end = pouring(c, (x0 + 2.75, y0 + 3.15), (x0 + 2.75, y0 + 2.0), 0.4, turn=100)
    sleeve(c, boxes[0], (x1 + 0.4, y0 + 2.0), (end[0] + 0.1, end[1] - 0.05), 0.75, 0.6)
    Art(c).dot(end, 0.36, "#F4CFA6", INK, 1.1)
    x0, y0, x1, _ = boxes[1]                                                         # 6: one spoon of the graph for each spoon of water
    Art(c).shape(box(x0 + 0.4, y0 + 0.4, x1 - 0.4, y0 + 3.3, 0.06), "#FFFFFF", "#5B6472", 1.2)
    spoons(c, x0 + 0.85, y0 + 1.75, 2, of=10, step=0.53, s=0.27)
    p = Art(c, (x0 + 1.5, y0 + 1.62), 0.62, turn=-128)
    p.made([(-0.2, 0.35), (0.2, 0.35), (0.06, 0.0), (-0.06, 0.0)], "wood", 90)
    p.shape(box(-0.2, 0.35, 0.2, 2.5, 0.02), "#F2C230", INK, 1.0)
    p.shape([(-0.08, 0.05), (0.08, 0.05), (0, -0.16)], INK, INK, 0.8)
    sleeve(c, boxes[1], (x1 - 1.4, y0 - 0.4), (x0 + 2.75, y0 + 0.85), 0.62, 0.5)
    Art(c).dot((x0 + 2.45, y0 + 1.0), 0.34, "#F4CFA6", INK, 1.1)
    x0, y0, x1, _ = boxes[2]                                                         # 7: the grandfather empties the bowl
    y = y0 + 0.3
    Art(c).stroke([(x0 + 0.1, y - 0.02), (x1 - 0.1, y - 0.02)], "#C9B08A", 1.4, soft=False)
    person(c, "mai", (x0 + 1.15, y), 0.44, left=(-1.0, 2.0), right=(1.0, 2.0), look=(1, -0.8))
    s = Art(c, (x0 + 3.0, y))
    s.shape(box(-0.72, 0.0, 0.72, 1.12, 0.04), "#FFFFFF", INK, 1.1)                  # the sink with its tap
    s.stroke([(0.0, 0.08), (0.0, 0.95)], "#C9B99C", 1.0, soft=False)
    s.stroke([(-0.5, 1.2), (-0.5, 1.75), (-0.38, 1.88), (-0.2, 1.84), (-0.17, 1.7)], "#46505C", 3.6)
    s.made(box(-0.8, 1.08, 0.8, 1.26, 0.05), "metal")
    g = person(c, "grandfather", (x1 - 1.35, y), 0.44, left=(-1.9, 3.75), right=(0.9, 2.0), look=(-1, -0.8))
    Art(c).shape(tube([(x0 + 3.36, y + 1.95), (x0 + 3.14, y + 1.75), (x0 + 3.05, y + 1.26)], 0.17, 0.13), WATER, WATER_EDGE, 0.8)
    bowl(Art(c, (x0 + 4.12, y + 1.78), 0.52, turn=72))
    hand(g, "grandfather", (-1.9, 3.75))
    _, g, x, y = room(c, boxes[3], right=(-2.6, 4.9))                                # 8: the grandfather lays the plastic
    test(Art(c, (x, y), 0.62), None)
    flat(Art(c, (x + 0.05, y + 1.3)), "plastic", 0.72)
    hand(g, "grandfather", (-2.6, 4.9))
