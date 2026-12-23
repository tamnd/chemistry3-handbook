"""S1, Chapter 2, fig:mat-hunt-steps. The hunt for ten things in four pictures. The grandfather is beside the child in each one."""

from _s1 import INK, PEOPLE, Art, box, hand, number, page, person, strip, tube
from _s1_02 import sofa

from chb.figlib import FULL, figure

COLOURS = "real"
H = 1.8


@figure("s1-02-lab-hunt-steps", size=(FULL, 2 * H), kind="story",
        alt="Four pictures. One: the grandfather carries a box of things out of the room, and Sam waits beside him. Two: Sam points at a sofa of cloth, and the grandfather stands beside him. Three: "
            "Sam touches the sofa, and the grandfather holds up a white card with the word cloth. Four: the floor from above, with three large cards with the names cloth, wood and "
            "paper, and a row of small white cards beside each name. The hand of Sam lays down a card, and the hand of the grandfather points at a row.")
def steps(c):
    page(c, FULL, 2 * H)
    b = strip(c, 2, FULL, H, y0=2.54 * H) + strip(c, 2, FULL, H, first=3)
    S = 0.44
    for x, y, *_ in b:
        Art(c).stroke([(x + 0.1, y + 0.5), (x + 6.45, y + 0.5)], "#C9B08A", 1.4, soft=False)
    x, y = b[0][0], b[0][1] + 0.25                          # 1: the grown-up makes the room ready
    person(c, "sam", (x + 1.6, y), S, look=(1, 0.4))
    g = person(c, "grandfather", (x + 4.6, y), S, left=(-0.9, 2.3), right=(0.9, 2.3), look=(-1, 0))
    k = Art(c, (x + 4.6, y + 1.05), 1.0)
    for q, col in ((-0.35, "#5B6472"), (0.05, "#E9C46A"), (0.4, "#7FB7D6")):
        k.shape(box(q - 0.12, 0.3, q + 0.14, 0.86, 0.05), col)
    k.shape(box(-0.72, -0.05, 0.72, 0.55, 0.05), "#D9B77E", "#8A7350", 1.2)
    for p in ((-1.18, 2.15), (1.18, 2.15)):
        hand(g, "grandfather", p)
    for n, step in ((1, 2), (2, 3)):                        # 2: point; 3: touch, and the card is written
        x, y = b[n][0], b[n][1] + 0.25
        sofa(Art(c, (x + 1.55, y + 0.05), 0.72), "cloth")
        p = person(c, "sam", (x + 3.45, y), S, left=(-2.0, 3.9) if step == 2 else (-2.3, 2.75), right=(1.0, 2.0), look=(-1.2, -0.4))
        hand(p, "sam", (-2.0, 3.9) if step == 2 else (-2.3, 2.75))
        g = person(c, "grandfather", (x + 5.35, y), S, left=(-1.0, 2.1) if step == 2 else (-0.75, 2.55), right=(0.85, 2.1), look=(-1, -0.2))
        if step == 3:
            Art(c).shape(box(x + 3.95, y + 1.1, x + 5.3, y + 1.85, 0.06), "#FFFFFF", "#5B6472", 1.4)
            c.text((x + 4.52, y + 1.48), "cloth", size="Large", color=INK)
            hand(g, "grandfather", (-0.15, 2.15))
    x0, y0, x1, y1 = b[3]                                   # 4: the floor from above, with the cards in rows
    a = Art(c)
    a.shape(box(x0, y0, x1, y1, 0.3), "#EAD9BF", "#C9B99C", 1.0)
    number(c, (x0 + 0.5, y1 - 0.5), 4)
    for r, (m, k) in enumerate((("cloth", 4), ("wood", 3), ("paper", 1))):
        q = y1 - 0.75 - 1.18 * r
        a.made(box(x0 + 0.98, q - 0.5, x0 + 2.44, q + 0.5, 0.05), m, width=1.0)
        a.shape(box(x0 + 1.08, q - 0.3, x0 + 2.34, q + 0.3, 0.05), "#FFFFFF", None, 0)
        c.text((x0 + 1.71, q), m, pos="center", size="Large", color=INK)
        for i in range(k):
            a.shape(box(x0 + 2.6 + 0.88 * i, q - 0.36, x0 + 3.35 + 0.88 * i, q + 0.36, 0.05), "#FFFFFF", "#5B6472", 1.2)
    v = Art(c, (x0 + 4.98, y1 - 2.12), 0.62)                  # the hand of Sam lays down a card, the hand of the grandfather points
    s = tube([(0.35, -0.15), (1.2, -0.75), (2.18, -1.14)], 0.62, 0.78)
    v.shape(s, PEOPLE["sam"]["top"])
    for t in (0.75, 1.2, 1.65):
        g = -0.15 - 0.62 * (t - 0.35)
        v.stroke([(t - 0.13, g - 0.3), (t + 0.17, g + 0.3)], "#3E9B5B", 3.2, soft=False)
    v.dot((0, 0), 0.4, PEOPLE["sam"]["skin"], INK, 1.1)
    v = Art(c, (x0 + 4.05, y1 - 3.3), 0.62)
    v.shape(tube([(0.1, -0.35), (0.35, -0.8), (0.55, -1.25)], 0.75, 0.85), PEOPLE["grandfather"]["top"])
    v.shape(tube([(0, 0), (-0.75, 0.3)], 0.22), PEOPLE["grandfather"]["skin"])
    v.dot((0, 0), 0.42, PEOPLE["grandfather"]["skin"], INK, 1.1)
