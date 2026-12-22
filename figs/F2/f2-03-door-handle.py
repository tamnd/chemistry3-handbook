"""F2, Chapter 3, fig:eha-door-handle. The way of a wet glove: pen, telephone, door handle, and then a bare hand."""

from _f2_03 import LIQUID, STEEL, drop, open_hand, pinch_hand

from chb.figlib import FULL, figure, tint


def smear(c, x, y, k=1.0):
    for u, v, r in ((-0.14, 0.03, 0.1), (0.05, -0.06, 0.12), (0.2, 0.08, 0.07)):
        c.circle((x + k * u, y + k * v), k * r, fill=tint(LIQUID, 0.2), color=None)


@figure("f2-03-door-handle", size=(FULL, 2.0), kind="drawing",
        alt="Five pictures from left to right with arrows between them: a gloved hand with a drop on it, a pen with a red mark, a telephone with a red mark, a door handle with "
            "a red mark, and a bare hand that takes the handle and has the red mark on its finger.")
def handle(c):
    c.view(0, 13.4, 0, 5.0)
    open_hand(c, (1.05, 1.62), 1.25, arm=0.2)
    drop(c, (1.1, 2.32), 0.14)
    # pen
    c.polygon([(3.35, 1.3), (3.6, 1.62), (4.75, 3.7), (4.4, 3.9), (3.3, 1.8)], fill=tint(STEEL, 0.6), width=0.9)
    c.path([(3.1, 1.05), (3.9, 1.05), (4.7, 1.12)], width=0.8)
    smear(c, 3.95, 2.65)
    # telephone
    c.rounded_rect(6.0, 1.0, 7.5, 3.9, 0.18, fill=tint(STEEL, 0.35), width=1.0)
    c.rounded_rect(6.12, 1.35, 7.38, 3.6, 0.05, fill="white", width=0.6)
    smear(c, 6.75, 2.2)
    # door handle
    c.polygon([(8.75, 0.3), (10.6, 0.3), (10.6, 4.7), (8.75, 4.7)], fill=tint("#8A6A2F", 0.75), width=0.9)
    c.rounded_rect(8.95, 1.7, 9.3, 3.1, 0.12, fill=tint(STEEL, 0.5), width=0.8)
    c.rounded_rect(9.0, 2.42, 10.3, 2.68, 0.12, fill=tint(STEEL, 0.25), width=0.9)
    smear(c, 9.85, 2.55)
    pinch_hand(c, (11.45, 2.5), 0.72, angle=0, gloved=False, arm=0.5)
    smear(c, 11.55, 2.52, 0.8)
    for x0, x1 in ((2.35, 2.95), (5.05, 5.7), (7.75, 8.45), (10.75, 11.25)):
        c.path([(x0, 2.55), (x1, 2.55)], color=LIQUID, width=1.1, arrow="->")
    for x, words in ((1.1, "wet glove"), (3.95, "pen"), (6.75, "phone"), (12.35, "bare hand")):
        c.text((x, 0.3), words, gap=0)
