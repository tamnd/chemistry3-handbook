"""F5, Chapter 10, the lab: the table after the first throw of thirty cards."""

import math

from _f5_10 import CHOSEN, FINE, LOST, STRUT, Dice, page

from chb.figlib import FULL, figure


def card(c, x, y, turn, cross):
    a, b, h = math.cos(turn), math.sin(turn), 0.27
    pts = [(x + a * u - b * v, y + b * u + a * v) for u, v in ((-h, -h), (h, -h), (h, h), (-h, h))]
    c.polygon(pts, color="ink", width=0.8, fill="#FFFDF5")
    if cross:
        for u, v in ((0.16, 0.16), (0.16, -0.16)):
            c.segment((x - a * u + b * v, y - b * u - a * v), (x + a * u - b * v, y + b * u + a * v), color=LOST, width=1.6)


@figure("f5-10-lab-thirty-cards", size=(FULL, 2.5), kind="drawing",
        alt="A table from the top. In the middle lie the square cards without a cross, turned in all directions. On the right the cards with a cross are laid "
            "aside in rows. On the left stand an open shoe box and its lid, and an arrow goes from the empty cards back to the box. In front lie a pencil and a "
            "sheet with the first number.")
def table(c):
    page(c, FULL, 2.5)
    c.rounded_rect(0.1, 0.1, 13.36, 6.25, 0.25, color="muted", width=1.0, fill="#F4EDE2")
    dice = Dice(12)
    left = sum(dice.next() >= 0.5 for _ in range(30))
    assert 11 <= left <= 19 and left != 15
    c.polygon([(0.5, 2.7), (3.3, 2.7), (3.3, 5.3), (0.5, 5.3)], color="ink", width=1.3, fill="#D6BC98")
    c.polygon([(0.68, 2.88), (3.12, 2.88), (3.12, 5.12), (0.68, 5.12)], color="ink", width=0.7, fill="#B99B72")
    c.text((1.9, 5.7), STRUT + "the box", size=FINE)
    c.polygon([(0.6, 0.45), (3.2, 0.45), (3.2, 2.2), (0.6, 2.2)], color="ink", width=1.1, fill="#D6BC98")
    c.text((1.9, 1.3), STRUT + "the lid", size=FINE)
    spots = [(i, j) for j in range(4) for i in range(5)]
    for k in range(left):
        i, j = spots[k]
        card(c, 4.75 + 0.86 * i + 0.16 * (dice.next() - 0.5), 4.95 - 0.86 * j + 0.16 * (dice.next() - 0.5), 1.5 * dice.next(), False)
    c.text((6.4, 5.75), STRUT + f"{left} empty: they play on", size=FINE, color=CHOSEN)
    c.arrow((4.35, 4.1), (3.45, 4.1), color=CHOSEN, width=1.8)
    for k in range(30 - left):
        card(c, 9.75 + 0.75 * (k % 5), 4.95 - 0.75 * (k // 5), 0, True)
    c.text((11.2, 5.75), STRUT + f"{30 - left} crosses: laid aside", size=FINE, color=LOST)
    c.polygon([(4.4, 0.35), (9.6, 0.35), (9.6, 1.5), (4.4, 1.5)], color="muted", width=0.8, fill="white")
    c.segment((4.4, 0.92), (9.6, 0.92), color="muted", width=0.6)
    for k in range(6):
        x = 5.7 + 0.65 * k
        c.segment((x, 0.35), (x, 1.5), color="muted", width=0.6)
        c.text((x + 0.32, 1.21), str(k + 1), size=FINE)
    c.text((5.05, 1.21), STRUT + "throw", size=FINE)
    c.text((5.05, 0.63), STRUT + "left", size=FINE)
    c.text((6.02, 0.63), str(left), size=FINE, color=CHOSEN)
    c.polygon([(10.3, 0.55), (12.5, 1.05), (12.45, 1.25), (10.25, 0.75), (9.95, 0.57)], color="ink", width=0.8, fill="#F2C14E")
