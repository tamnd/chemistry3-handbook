"""S1, Chapter 10, fig:frm-sheep-to-jumper. Four people at work: shear, wash, spin, knit."""

from _s1 import Art, box, oval, page, person
from _s1_10 import GRASS, WATER, WOOL, WOOL_LINE, fleece, floor, four, hat, jumper, sheep, vat, yarn

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-sheep-to-jumper", size=(FULL, 3.5), kind="story",
        alt="Four pictures. One: a worker cuts the wool from a sheep. A part of the back has no wool. Two: a worker washes the white wool in a large vat. "
            "Three: a worker sits behind a wheel that turns wool into yarn. Four: a worker knits a red jumper, and a ball of red yarn lies near her.")
def sheep_to_jumper(c):
    page(c, FULL, 3.5)
    b1, b2, b3, b4 = four(c, 3.5)
    floor(c, b1, 0.8, GRASS)
    x, y = b1[0], b1[1]
    p = person(c, "shearer", (x + 4.6, y + 0.75), 0.5, left=(-2.6, 3.1), right=(1.1, 2.4), mood="calm", look=(-0.9, -0.6))
    hat(p, "shearer")
    sheep(Art(c, (x + 2.75, y + 0.45), 1.0), shorn=0.42)
    q = Art(c, (x + 3.05, y + 2.35))
    q.shape(box(0.0, 0.0, 0.62, 0.24, 0.08), "#5B6472")
    q.shape([(0.0, 0.02), (-0.22, 0.05), (-0.22, 0.2), (0.0, 0.22)], "#DDE3EA")
    p.dot((-2.45, 3.15), 0.27, "#EFC49A")
    floor(c, b2, 0.8)
    x, y = b2[0], b2[1]
    p = person(c, "washer", (x + 4.5, y + 0.6), 0.52, left=(-2.0, 3.0), right=(-1.1, 2.55), look=(-0.9, -0.6))
    hat(p, "washer")
    fleece(Art(c, (x + 2.5, y + 1.05), 1.0), 0.95)
    vat(Art(c, (x + 2.5, y + 0.4), 1.0), 1.5, 1.05, WATER)
    fleece(Art(c, (x + 2.35, y + 1.38), 1.0), 0.75)
    floor(c, b3, 0.8)
    x, y = b3[0], b3[1]
    p = person(c, "spinner", (x + 4.75, y + 0.6), 0.52, left=(-1.9, 2.7), right=(-1.2, 2.2), look=(-0.9, -0.5))
    hat(p, "spinner")
    q = Art(c, (x + 2.5, y + 0.4))
    q.stroke([(-0.7, 0.0), (0.0, 1.45)], "#7A4B22", 5.0, soft=False)
    q.stroke([(0.7, 0.0), (0.0, 1.45)], "#7A4B22", 5.0, soft=False)
    c.path(q.T(oval((0, 1.45), 1.05, 1.05, n=60)), closed=True, color="#7A4B22", width=6.0)
    c.path(q.T(oval((0, 1.45), 1.05, 1.05, n=60)), closed=True, color="#DDAE74", width=3.6)
    for dx, dy in ((1, 0), (0.707, 0.707), (0, 1), (-0.707, 0.707)):
        q.stroke([(-dx, 1.45 - dy), (dx, 1.45 + dy)], "#B57F45", 1.8, soft=False)
    q.dot((0, 1.45), 0.17, "#DDAE74", "#7A4B22", 1.2)
    q.stroke([(0.55, 2.35), (0.95, 2.1), (1.28, 1.6)], WOOL_LINE, 3.2)
    q.stroke([(0.55, 2.35), (0.95, 2.1), (1.28, 1.6)], WOOL, 1.8)
    yarn(Art(c, (x + 0.85, y + 0.35)), 0.42, fill=WOOL, line=WOOL_LINE)
    floor(c, b4, 0.8)
    x, y = b4[0], b4[1]
    p = person(c, "maker", (x + 3.6, y + 0.6), 0.52, left=(-1.05, 2.75), right=(1.05, 2.75), look=(0, -0.9))
    hat(p, "maker")
    q = Art(c, (x + 3.6, y + 1.05), 0.85)
    jumper(q, part=0.5)
    q.stroke([(-1.05, 1.32), (0.5, 1.1)], "#7A4B22", 3.4, soft=False)
    q.stroke([(1.05, 1.32), (-0.5, 1.1)], "#7A4B22", 3.4, soft=False)
    for h in (-1.05, 1.05):
        p.dot((h, 2.75), 0.24, "#F4CFA6", width=1.1)
    yarn(Art(c, (x + 1.3, y + 0.35)), 0.55, tail=[(0.45, 0.1), (1.0, 0.05), (1.5, 0.3), (1.95, 0.9)])
