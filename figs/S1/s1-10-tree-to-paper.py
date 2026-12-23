"""S1, Chapter 10, fig:frm-tree-to-paper. The way of paper: a tree, small pieces of wood, a wet mash, a sheet."""

from _s1 import Art, box, page, person, thing
from _s1_10 import GRASS, chips, floor, four, hat, log, tree, vat

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-tree-to-paper", size=(FULL, 3.5), kind="story",
        alt="Four pictures. One: a worker with a yellow helmet stands beside a tall tree and a log. Two: a heap of small flat pieces of wood. Three: a "
            "worker lifts a frame with a net out of a large vat of white mash, and water drops fall. Four: a white sheet of paper with lines, and a book.")
def tree_to_paper(c):
    page(c, FULL, 3.5)
    b1, b2, b3, b4 = four(c, 3.5)
    floor(c, b1, 0.8, GRASS)
    x, y = b1[0], b1[1]
    tree(Art(c, (x + 2.3, y + 0.65)), h=3.5, w=1.15)
    p = person(c, "forester", (x + 5.1, y + 0.75), 0.48, left=(-1.1, 2.0), right=(1.1, 2.0), look=(-0.9, 0.5))
    hat(p, "forester")
    log(Art(c, (x + 3.5, y + 0.22)), 0.95, 0.24)
    floor(c, b2, 0.8)
    x, y = b2[0], b2[1]
    chips(Art(c, (x + 3.2, y + 0.45), 1.25), 1.7)
    floor(c, b3, 0.8)
    x, y = b3[0], b3[1]
    p = person(c, "maker", (x + 3.3, y + 0.75), 0.5, left=(-1.75, 3.35), right=(1.75, 3.35), look=(0, -0.9))
    hat(p, "maker")
    vat(Art(c, (x + 3.3, y + 0.3)), 1.75, 0.95)
    q = Art(c, (x + 3.3, y + 1.95))
    q.shape([(-0.95, 0.0), (0.95, 0.0), (0.8, 0.62), (-0.8, 0.62)], "#DDAE74", "#7A4B22", 1.3)
    q.shape([(-0.78, 0.1), (0.78, 0.1), (0.68, 0.52), (-0.68, 0.52)], "#FBFAF3", "#A79F88", 1.0)
    for k in range(1, 8):
        q.stroke([(-0.78 + 0.195 * k, 0.1), (-0.68 + 0.17 * k, 0.52)], "#CFC8B4", 0.8, soft=False)
    for dx in (-0.6, -0.1, 0.45):
        q.stroke([(dx, -0.12), (dx, -0.34)], "#4A9CC7", 2.4, soft=False)
    for h in (-1.75, 1.75):
        p.dot((h, 3.35), 0.24, "#F4CFA6", width=1.1)
    floor(c, b4, 0.8)
    x, y = b4[0], b4[1]
    thing(Art(c, (x + 2.1, y + 0.55), 1.3), "sheet", "paper")
    thing(Art(c, (x + 4.7, y + 0.55), 1.05), "book", "paper")
