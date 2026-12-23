"""E1, Chapter 7, fig:bak-where-does-the-sour-go. What is in a fresh cola and in a flat one, as a scheme without counts to scale."""

from _e1_07 import ACID, CRUST, STARCH, bubbles, page, unit

from chb.figlib import BACK, FULL, figure, tint

H = 2.1
SUGAR = ((0.5, 0.6), (1.3, 1.5), (2.2, 0.7), (2.9, 1.8), (0.6, 2.7), (2.0, 2.6), (3.0, 3.1))
STAYS = ((1.1, 2.1), (2.6, 1.3), (1.4, 3.3))
GOES = ((0.5, 1.8), (1.7, 0.9), (2.4, 3.4))


def drink(c, x, fresh):
    c.path([(x, 1.0), (x + 3.5, 1.0), (x + 3.5, 4.3), (x, 4.3)], closed=True, color=None, fill=tint(CRUST, 0.8), layer=BACK)
    c.path([(x, 5.05), (x, 1.0), (x + 3.5, 1.0), (x + 3.5, 5.05)], color="ink", width=1.4)
    for p, q in SUGAR:
        unit(c, x + p, 1.0 + 0.82 * q, 0.22, STARCH, 0.7)
    for p, q in STAYS:
        c.circle((x + p, 1.0 + 0.82 * q), 0.18, n=36, color=ACID, fill=ACID, width=0.6)
    if fresh:
        for p, q in GOES:
            c.circle((x + p, 1.0 + 0.82 * q), 0.18, n=36, color=ACID, fill="white", width=1.4)
        spots = [(x + p, 1.0 + 0.82 * q) for p, q in (*SUGAR, *STAYS, *GOES)]
        bubbles(c, lambda p, q, r: x + r < p < x + 3.5 - r and 1.0 + r < q < 4.3 - r and all((p - a) ** 2 + (q - b) ** 2 > (r + 0.27) ** 2 for a, b in spots),
                (x, 1.0, x + 3.5, 4.3), 26, (0.05, 0.13), 3)


@figure("e1-07-where-does-the-sour-go", size=(FULL, H), kind="story",
        alt="Two glasses of cola. The fresh one holds bubbles, three rings for carbonic acid, three red dots for phosphoric acid and seven tiles of sugar. The flat one holds "
            "the same red dots and the same tiles, and no bubbles and no rings.")
def where_does_the_sour_go(c):
    page(c, FULL, H, 0.33)
    drink(c, 0.2, True)
    drink(c, 5.0, False)
    c.path([(3.95, 3.0), (4.75, 3.0)], color="ink", width=1.0, arrow="->")
    c.text((1.95, 0.5), "fresh")
    c.text((6.75, 0.5), "flat")
    c.text((9.1, 5.5), "goes", pos="right", gap=0, color="mutedtext")
    c.circle((9.3, 4.85), 0.13, n=36, color="muted", fill="white", width=0.6)
    c.text((9.6, 4.85), "carbon dioxide", pos="right", gap=0)
    c.circle((9.3, 4.2), 0.18, n=36, color=ACID, fill="white", width=1.4)
    c.text((9.6, 4.2), "carbonic acid: sour", pos="right", gap=0)
    c.text((9.1, 3.2), "stays", pos="right", gap=0, color="mutedtext")
    c.circle((9.3, 2.55), 0.18, n=36, color=ACID, fill=ACID, width=0.6)
    c.text((9.6, 2.55), "phosphoric acid: sour", pos="right", gap=0)
    unit(c, 9.3, 1.9, 0.22, STARCH, 0.7)
    c.text((9.6, 1.9), "sugar: sweet", pos="right", gap=0)
