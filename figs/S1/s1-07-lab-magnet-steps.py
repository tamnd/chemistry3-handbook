"""S1, Chapter 7, fig:stk-magnet-steps. The five steps of the lab. The magnet is in the hand of the grandfather in each one."""

from _s1 import INK, MATERIALS, Art, box, hand, page, person, strip, table, thing
from _s1_07 import can, lid, magnet

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.78


def paper(c, p, marks, s=1.0):
    """The sheet with its two boxes. marks = (pull, no pull)."""
    a = Art(c, p, s)
    a.shape(box(-1.35, 0, 1.35, 1.7, 0.03), "#FFFFFF", "#5B6472", 1.2)
    for k, (n, word) in enumerate(zip(marks, ("pull", "no pull"), strict=True)):
        x = -0.65 + 1.3 * k
        a.shape(box(x - 0.58, 0.12, x + 0.58, 1.58, 0.03), None, "#5B6472", 1.0)
        if s > 0.8:                                          # in the small sheet the words would touch
            a.word((x, 1.32), word, size="scriptsize")
        for i in range(n):
            a.stroke([(x - 0.36 + 0.24 * i, 0.35), (x - 0.32 + 0.24 * i, 0.95)], INK, 2.4, soft=False)


def grandpa(c, x, y, spot, turn, mai, right=(1.0, 2.0)):
    """The grandfather with the magnet at `spot` (in his units), and Mai, who points."""
    g = person(c, "grandfather", (x, y), 0.4, left=spot, right=right, look=(-1, -0.3))
    magnet(g.sub((spot[0] - 0.42, spot[1]), 0.62, turn=turn))
    hand(g, "grandfather", spot)
    if mai:
        person(c, "mai", (mai, y), 0.4, left=(-1.75, 3.0), right=(1.0, 2.0), look=(-1, 0))
    return g


@figure("s1-07-lab-magnet-steps", size=(FULL, 2 * H), kind="story",
        alt="Five pictures. One: a sheet with two boxes, pull and no pull, and a pencil; the grandfather holds the magnet beside it. Two: Mai points at a wooden door, and the grandfather stands beside her with the "
            "magnet in his hand. Three: he holds the magnet to the middle of the door, and one mark is in the box no pull. Four: he holds the magnet to a cushion on a wooden chair. Five: at the "
            "table he brings the magnet near a can that lies on its side; a lid and a second can lie beside it.")
def steps(c):
    page(c, FULL, 2 * H)
    up = strip(c, 3, FULL, H, y0=2.54 * H)
    low = strip(c, 2, FULL, H, first=4)
    a = Art(c)
    for b in up + low:
        a.stroke([(b[0] + 0.1, b[1] + 0.38), (b[2] - 0.1, b[1] + 0.38)], "#C9B08A", 1.4, soft=False)
    x, y = up[0][0], up[0][1]                                # 1: the sheet
    paper(c, (x + 1.55, y + 1.0), (0, 0))
    p = Art(c, (x + 0.75, y + 0.55), 0.7, turn=-75)
    p.shape(box(-0.13, 0.3, 0.13, 2.3, 0.02), "#F2C230", INK, 1.0)
    p.made([(-0.13, 0.3), (0.13, 0.3), (0, 0)], "wood", 90)
    grandpa(c, x + 3.35, y + 0.45, (-0.35, 2.35), 0, None)
    x = up[1][0]                                             # 2: point and guess
    thing(Art(c, (x + 0.95, y + 0.4), 1.2), "door", "wood")
    person(c, "mai", (x + 2.35, y + 0.45), 0.4, left=(-1.55, 3.7), right=(0.9, 2.0), look=(-1, 0))
    grandpa(c, x + 3.55, y + 0.45, (-0.5, 2.2), 0, None, right=(0.8, 2.0))
    x = up[2][0]                                             # 3: the magnet at the door, and a mark
    thing(Art(c, (x + 0.95, y + 0.4), 1.2), "door", "wood")
    grandpa(c, x + 2.35, y + 0.45, (-1.6, 3.35), 90, None, right=(0.9, 2.0))
    paper(c, (x + 3.42, y + 1.1), (0, 1), 0.52)
    x, y = low[0][0], low[0][1]                              # 4: a cushion and a chair
    thing(Art(c, (x + 1.45, y + 0.4), 0.92), "chair", "wood")
    thing(Art(c, (x + 1.62, y + 1.42), 0.5), "pillow", "cloth")
    grandpa(c, x + 3.3, y + 0.45, (-1.75, 2.95), 90, None, right=(1.0, 2.0))
    person(c, "mai", (x + 5.1, y + 0.45), 0.4, left=(-1.5, 3.2), right=(0.95, 2.0), look=(-1, -0.4))
    x, y = low[1][0], low[1][1]                              # 5: the table
    person(c, "mai", (x + 0.95, y + 0.45), 0.4, left=(-0.9, 2.0), right=(1.65, 3.5), look=(1, -0.4))
    g = person(c, "grandfather", (x + 5.5, y + 0.45), 0.4, left=(-2.15, 3.55), right=(0.9, 2.0), look=(-1, -0.5))
    table(c, x + 1.6, x + 5.0, y + 1.75, 0.35, leg=y + 0.4)
    lid(Art(c, (x + 2.25, y + 1.48), 0.32))
    can(Art(c, (x + 2.95, y + 1.5), 0.34), "aluminium")
    k = Art(c, (x + 3.6, y + 1.72), 0.36, turn=-90)
    k.shape(box(-0.72, 0.0, 0.72, 1.9, 0.12), MATERIALS["metal"][0], MATERIALS["metal"][1], 1.2)
    for q in (0.25, 0.4, 1.5, 1.65):
        k.stroke([(-0.72, q), (0.72, q)], MATERIALS["metal"][1], 0.8, soft=False)
    magnet(g.sub((-2.0, 3.2), 0.62, turn=-35))
    hand(g, "grandfather", (-1.85, 3.4))
