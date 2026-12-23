"""E1, Chapter 7, fig:bak-cake-that-fell. Four pictures of a cake whose oven door was opened too early, as a scheme."""

from _e1_07 import CRUST, DOUGH, page, slice_of_cake, swollen

from chb.figlib import BACK, FULL, figure, tint

H = 1.96
HOT, COOL = "#B45309", "#1D4ED8"
LOSS = 1 - swollen(70)[0] / swollen(80)[0]
assert round(LOSS, 2) == 0.25
FRAMES = (("in the oven", "80 °C, soft", 1.0, 0.0), ("the door opens", "cool air comes in", 1.0, 0.0), ("70 °C", "bubbles shrink", 0.94, 0.3), ("on the table", "the middle has sunk", 0.9, 0.85))


@figure("e1-07-cake-that-fell", size=(FULL, H), kind="story",
        alt="Four pictures of a cake cut through. In the oven it is high and round. Then the door opens and blue arrows of cool air come in. In the third picture the top is "
            "a bit lower in the middle. In the last one the cake has a deep hollow in the middle.")
def cake_that_fell(c):
    page(c, FULL, H, 0.23)
    for i, (a, b, k, dent) in enumerate(FRAMES):
        x = 0.1 + 3.36 * i
        ground = COOL if i else HOT
        if i < 3:
            c.path([(x, 1.35), (x + 3.1, 1.35), (x + 3.1, 5.1), (x, 5.1)], closed=True, color=ground, width=0.7, fill=tint(ground, 0.92), layer=BACK)
        c.segment((x + 0.15, 1.6), (x + 2.95, 1.6), color="muted", width=1.1)
        slice_of_cake(c, x + 0.3, 1.64, 2.5, 2.3 * k, DOUGH, 0.7, CRUST, 2.0, n=46, r=(0.04, 0.13 - 0.02 * i), seed=6, dent=dent)
        c.text((x + 1.55, 0.95), a)
        c.text((x + 1.55, 0.4), b, color="mutedtext")
        if i == 1:
            for y in (4.75, 4.4):
                c.path([(x + 2.9, y), (x + 1.2, y)], color=COOL, width=1.0, arrow="->")
