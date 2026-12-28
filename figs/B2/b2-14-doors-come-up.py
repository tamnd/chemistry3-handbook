"""B2, Chapter 14, doors come up."""

from _b2_13 import balls
from _b2_14 import BLOOD, DOOR, GREY, INSULIN, page, sugar, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-14-doors-come-up", size=(FULL, H), kind="story",
        alt="Two pieces of a muscle cell under a wall. Left, no insulin on the receptor: five doors sit in bubbles inside, one in the wall, and much glucose stays outside. Right, insulin sits on the receptor, five doors stand in the wall, and glucose is inside the cell.")
def f(c):
    page(c, FULL, H)
    def gate(x, y, lying=True):
        for s in (-1, 1):
            c.rounded_rect(x + s * 0.17 - 0.09, y - 0.2, x + s * 0.17 + 0.09, y + 0.2, 0.05, fill=tint(DOOR, 0.35), color=DOOR, width=1.0)

    for side, (x0, head) in enumerate(((0.15, "little insulin"), (6.85, "after a meal"))):
        x1, wall = x0 + 6.45, 4.1
        c.rounded_rect(x0, 0.2, x1, 5.95, 0.12, fill=tint(BLOOD, 0.9), color=GREY, width=0.9)
        c.rounded_rect(x0, 0.2, x1, wall, 0.12, fill="#FEF7ED", color=None)
        words(c, x0 + 3.22, 6.35, head)
        words(c, x1 - 0.2, 5.6, "blood", BLOOD, pos="left")
        words(c, x1 - 0.2, 0.55, "muscle cell", GREY, pos="left")
        doors = [x0 + 5.6] if side == 0 else [x0 + 1.9 + 0.93 * k for k in range(5)]
        cuts = sorted(doors)
        x = x0
        for d in [*cuts, x1 + 0.27]:
            c.segment((x, wall), (d - 0.27, wall), color="#92400E", width=4.5)
            x = d + 0.27
        for d in cuts:
            gate(d, wall)
        r = x0 + 0.75
        c.polygon([(r - 0.12, wall - 0.75), (r + 0.12, wall - 0.75), (r + 0.12, wall + 0.35), (r + 0.4, wall + 0.75), (r + 0.18, wall + 0.75), (r, wall + 0.5),
                   (r - 0.18, wall + 0.75), (r - 0.4, wall + 0.75), (r - 0.12, wall + 0.35)], fill="#CBD5E1", color="#475569", width=1.0)
        if side:
            c.circle((r, wall + 0.8), 0.2, fill=INSULIN, color=INSULIN, width=0.6)
            words(c, r - 0.3, wall + 1.4, "insulin", INSULIN, pos="right")
            for d in cuts:
                c.arrow((d, wall + 0.65), (d, wall - 0.6), color="#A16207", width=1.4)
                sugar(c, d, wall + 0.95, 0.15)
                sugar(c, d + 0.1, wall - 0.95, 0.15)
            for a, b in ((2.2, 2.3), (3.4, 1.9), (4.6, 2.4), (2.9, 1.2), (4.1, 1.2)):
                sugar(c, x0 + a, b, 0.15)
        else:
            for a, b in ((1.7, 0.7), (2.4, 1.2), (3.0, 0.6), (3.5, 1.3), (4.1, 0.7), (4.6, 1.35), (5.05, 0.75), (2.05, 1.65)):
                sugar(c, x0 + a, wall + b, 0.15)
            for a, b in ((1.4, 1.35), (2.7, 1.5), (4.0, 1.35), (2.0, 2.65), (3.4, 2.65)):
                c.circle((x0 + a, b), 0.44, fill="white", color="#92400E", width=1.8)
                gate(x0 + a, b)
            words(c, x0 + 0.25, 0.55, "doors in bubbles", DOOR, pos="right")
