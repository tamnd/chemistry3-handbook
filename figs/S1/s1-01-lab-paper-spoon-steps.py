"""S1, Chapter 1, fig:cho-paper-spoon-steps. The six steps of the lab, as two pictures. The grandfather is beside Mai, and she has both feet on the floor."""

from _s1 import INK, WATER, WATER_EDGE, Art, bowl, box, hand, jug, page, person, spoon, strip, table, towel, tube
from _s1_01 import paper_spoon

from chb.figlib import FULL, figure

COLOURS = "real"
LEVEL = {1: (0.8, 0.0), 4: (0.75, 0.1), 6: (0.5, 0.45)}      # the water in the two bowls, which wanders from the first to the second
H = 1.76                                                    # the height of one row in inches


def room(c, b, step):
    """Mai on the left, the grandfather on the right, the table with the two bowls between them."""
    x, y = b[0], b[1] + 0.3
    a = Art(c)
    a.stroke([(x + 0.1, y - 0.02), (b[2] - 0.1, y - 0.02)], "#C9B08A", 1.4, soft=False)
    reach = {1: (0.95, 2.0), 4: (2.7, 4.6), 6: (2.7, 4.6)}[step]
    m = person(c, "mai", (x + 1.15, y), 0.44, left=(-1.0, 2.0), right=reach, look=(1, -0.6))
    g = person(c, "grandfather", (b[2] - 1.08, y), 0.44, left=(-2.76, 4.66) if step == 1 else (-1.0, 2.2), right=(0.9, 2.0), look=(-1, -0.6))
    table(c, x + 2.0, b[2] - 1.72, y + 1.35, 0.22, leg=y)
    towel(Art(c, ((x + 2.0 + b[2] - 1.72) / 2, y + 1.36)), 1.25, y=0.0, h=0.13)
    q = (x + 2.0 + b[2] - 1.72) / 2
    for k in (0, 1):
        bowl(Art(c, (q - 0.62 + 1.24 * k, y + 1.36), 0.45), level=LEVEL[step][k])
    if step == 1:
        j = Art(c, (q + 0.67, y + 2.05), 0.4, turn=62, flip=True)
        Art(c).shape(tube([(q - 0.22, y + 2.16), (q - 0.42, y + 2.05), (q - 0.5, y + 1.8)], 0.13, 0.1), WATER, WATER_EDGE, 0.8)
        jug(j)
        hand(g, "grandfather", (-2.76, 4.66))
    elif step == 4:
        paper_spoon(Art(c, (x + 2.95, y + 1.98), 0.3, flip=True))
        hand(m, "mai", (2.7, 4.6))
    else:
        spoon(Art(c, (x + 2.2, y + 2.02), 0.4, turn=-86), "wood")
        hand(m, "mai", (2.7, 4.6))


@figure("s1-01-lab-paper-spoon-steps", size=(FULL, 2 * H), kind="story",
        alt="Four pictures. One: the grandfather pours cold water from a jug into the first of two yellow bowls, which stand side by side on a towel on the table. The second bowl is empty. Mai stands "
            "beside the table with both feet on the floor. Two: a sheet of paper is folded in half the long way. Three: one end of the folded paper is turned up, and it looks "
            "like a long scoop. Four: Mai carries water from bowl to bowl with the paper spoon. The first bowl is nearly "
            "full, and the second has a little water. The grandfather stands beside her.")
def steps(c):
    page(c, FULL, 2 * H)
    boxes = strip(c, 2, FULL, H, y0=2.54 * H) + strip(c, 2, FULL, H, first=3)
    room(c, boxes[0], 1)
    room(c, boxes[3], 4)
    x, y = boxes[1][0], boxes[1][1]                         # 2: fold the paper the long way
    a = Art(c, (x + 1.9, y + 1.75))
    a.made(box(-1.25, -0.85, 1.25, 0.85, 0.02), "paper", 0)
    for k in range(9):                                      # the dashed middle line
        a.stroke([(-1.2 + 0.28 * k, 0), (-1.04 + 0.28 * k, 0)], INK, 1.6, soft=False)
    a.stroke([(1.4, 0.75), (1.75, 0.0), (1.42, -0.7)], INK, 1.8)
    a.stroke([(1.72, -0.55), (1.42, -0.7), (1.48, -0.35)], INK, 1.8, soft=False)
    a = Art(c, (x + 4.95, y + 1.9))
    a.made(box(-1.2, -0.42, 1.2, 0.42, 0.02), "paper", 0, seed=2)
    a.stroke([(-1.2, -0.42), (1.2, -0.42)], INK, 2.4, soft=False)
    x, y = boxes[2][0], boxes[2][1]                         # 3: the end goes up, and the spoon is ready
    paper_spoon(Art(c, (x + 3.35, y + 1.45), 1.15))
    Art(c).stroke([(x + 0.75, y + 1.0), (x + 0.45, y + 1.7), (x + 0.62, y + 2.4)], INK, 1.8)
    Art(c).stroke([(x + 0.38, y + 2.15), (x + 0.62, y + 2.4), (x + 0.78, y + 2.08)], INK, 1.8, soft=False)


@figure("s1-01-lab-paper-spoon-steps-2", size=(FULL, H), kind="story",
        alt="Two pictures. Five: a hand draws a mark on a sheet beside a small paper spoon, one mark for each trip. Six: Mai carries water with a large wooden spoon. Both bowls are half full now. The "
            "grandfather stands beside her.")
def steps_2(c):
    page(c, FULL, H)
    boxes = strip(c, 2, FULL, H, first=5)
    room(c, boxes[1], 6)
    x, y = boxes[0][0], boxes[0][1]                         # 5: one mark for each trip
    a = Art(c, (x + 3.2, y + 0.5))
    a.shape(box(-2.3, 0, 2.3, 2.9, 0.06), "#FFFFFF", "#5B6472", 1.2)
    paper_spoon(Art(c, (x + 2.1, y + 2.35), 0.32))
    for k in range(4):
        a.stroke([(-1.85 + 0.5 * k, 0.55), (-1.8 + 0.5 * k, 1.35)], INK, 3.0, soft=False)
    p = a.sub((0.22, 0.6), 0.75, turn=-32)
    p.made([(-0.2, 0.35), (0.2, 0.35), (0.06, 0.0), (-0.06, 0.0)], "wood", 90)
    p.shape(box(-0.2, 0.35, 0.2, 2.5, 0.02), "#F2C230", INK, 1.0)
    p.shape([(-0.08, 0.05), (0.08, 0.05), (0, -0.16)], INK, INK, 0.8)
    a.shape(tube([(2.9, 0.1), (1.35, 0.85)], 0.62, 0.5), "#E4483C")
    a.dot((1.12, 1.15), 0.38, "#F4CFA6", INK, 1.1)
