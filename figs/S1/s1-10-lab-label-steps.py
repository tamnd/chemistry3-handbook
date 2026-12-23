"""S1, Chapter 10, fig:frm-lab-label-steps. Four steps: the clothes on the table, a label, a card, the count."""

from _s1 import TABLE, Art, box, page, person, thing
from _s1_10 import cardpic, floor, four, jumper, table_card

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-lab-label-steps", size=(FULL, 3.5), kind="story",
        alt="Four pictures. One: the grandfather lays clean clothes on a table, and Mai stands beside him. Two: a shirt with a small label that says "
            "cotton. Three: Mai lays a card with a cotton bush on the shirt. Four: a sheet with three cards and marks beside them, and a pencil.")
def lab_label_steps(c):
    page(c, FULL, 3.5)
    b1, b2, b3, b4 = four(c, 3.5)
    floor(c, b1, 0.55)
    x, y = b1[0], b1[1]
    person(c, "mai", (x + 1.35, y + 0.35), 0.52, left=(-1.0, 2.0), right=(1.0, 2.0), look=(0.9, -0.3))
    person(c, "grandfather", (x + 5.3, y + 0.35), 0.52, left=(-1.75, 3.0), right=(1.1, 2.1), look=(-0.9, -0.5))
    q = Art(c, (x + 3.3, y + 0.35))
    for dx in (-0.95, 0.75):
        q.shape(box(dx, 0.0, dx + 0.2, 1.1, 0.03), "#D2A067", "#9A6A3A", 1.1)
    q.shape([(-1.0, 1.55), (1.0, 1.55), (1.25, 1.1), (-1.25, 1.1)], TABLE, "#9A6A3A", 1.2)
    q.shape(box(-0.85, 1.3, 0.05, 1.52, 0.08), "#A894DC", "#4B3A86", 1.1)
    q.shape(box(-0.8, 1.52, 0.0, 1.72, 0.08), "#E4483C", "#8E241C", 1.1)
    q.shape(box(0.15, 1.3, 0.85, 1.5, 0.08), "#5B8FCB", "#2F4F7A", 1.1)
    floor(c, b2, 4.35, TABLE)
    x, y = b2[0], b2[1]
    thing(Art(c, (x + 2.35, y + 0.35), 1.65), "shirt", "cloth")
    q = Art(c, (x + 4.95, y + 2.1))
    q.stroke([(-2.35, 1.5), (-1.25, 0.6)], "#2B2B33", 1.4, soft=False)
    q.stroke([(-2.35, 1.5), (-1.25, -0.6)], "#2B2B33", 1.4, soft=False)
    q.shape(box(-1.25, -0.6, 1.3, 0.6, 0.08), "#FFFFFF", "#2B2B33", 1.3)
    q.word((0.02, 0.0), "cotton")
    Art(c, (x + 2.35, y + 0.35), 1.65).shape(box(-0.12, 1.75, 0.12, 1.95, 0.02), "#FFFFFF", "#2B2B33", 1.0)
    floor(c, b3, 4.35, TABLE)
    x, y = b3[0], b3[1]
    thing(Art(c, (x + 3.4, y + 0.3), 1.72), "shirt", "cloth")
    table_card(c, (x + 3.4, y + 1.95), 1.45, 1.9, "cotton")
    q = Art(c)
    from _s1 import tube
    q.shape(tube([(x + 6.3, y + 0.6), (x + 5.2, y + 1.2)], 0.95, 0.75), "#E4483C")
    q.shape(tube([(x + 5.2, y + 1.2), (x + 4.45, y + 1.6)], 0.42, 0.36), "#F4CFA6")
    q.dot((x + 4.25, y + 1.68), 0.3, "#F4CFA6", "#2B2B33", 1.1)
    floor(c, b4, 4.35, TABLE)
    x, y = b4[0], b4[1]
    q = Art(c)
    q.shape(box(x + 0.9, y + 0.25, x + 5.0, y + 4.1, 0.05), "#FFFFFF", "#5B6472", 1.2)
    for k, (what, n) in enumerate((("cotton", 3), ("sheep", 1), ("pump", 1))):
        h = y + 3.42 - 1.25 * k
        table_card(c, (x + 1.95, h), 1.25, 1.1, what)
        for i in range(n):
            q.stroke([(x + 3.05 + 0.4 * i, h - 0.35), (x + 3.12 + 0.4 * i, h + 0.35)], "#2B2B33", 3.0, soft=False)
    thing(Art(c, (x + 5.65, y + 1.0), 1.0), "pencil", "wood")
