"""T2, Chapter 3, fig:cdc-summary-heat. The chapter in four pictures: slope, hand, row, clock."""

from _t2_03 import BACK, BRICK, COLD, FULL, GREY, HEAT, MAIN, STILL, WATER, falls, figure, flux, hand, hatch, page, rect, tint, words


@figure("t2-03-summary-heat", size=(FULL, 3.0), kind="drawing",
        alt="Four panels. The slope: a line that falls between a hot and a cold face with a wavy arrow. The hand: a hand on a face. The row: four boxes of different lengths. The clock: two "
            "warm zones, the second twice as deep after four times the time.")
def views(c):
    page(c, FULL, 3.0)
    heads = (("the slope", ["drives the heat"]), ("the hand", ["feels the flux,", "not the temperature"]), ("the row", ["the largest", "resistance decides"]),
             ("the clock", ["four times the time", "for twice the depth"]))
    for i, (head, foot) in enumerate(heads):
        x = 0.2 + 3.33 * i
        c.rounded_rect(x, 0.2, x + 3.18, 7.4, 0.14, color=GREY, width=0.8, fill=tint(GREY, 0.97), layer=BACK)
        words(c, x + 1.59, 6.95, head, colour=HEAT)
        words(c, x + 1.59, 1.0, foot)
    c.segment((0.7, 2.0), (0.7, 6.2), color=HEAT, width=3.0)
    c.segment((2.9, 2.0), (2.9, 6.2), color=COLD, width=3.0)
    c.segment((0.7, 5.8), (2.9, 3.7), color="ink", width=1.9)
    flux(c, (0.9, 2.7), (2.7, 2.7), "heat", width=1.7)
    hatch(c, 3.65, 2.0, 4.5, 6.2)
    hand(c, 4.52, 4.3, 0.95)
    flux(c, (4.4, 5.0), (3.75, 5.0), "heat", width=1.5)
    x = 7.05
    for w, ink in ((0.25, WATER), (0.45, BRICK), (1.85, STILL), (0.12, WATER)):
        rect(c, x, 2.3, x + w, 3.2, colour=ink, fill=ink, k=0.7, width=0.9)
        x += w
    c.path([(7.05, 5.8), (x, 3.7)], color=HEAT, width=1.9)
    for y, h, name in ((4.5, 0.55, "1 h"), (2.3, 1.1, "4 h")):
        rect(c, 10.55, y, 13.0, y + 1.3, colour=GREY, fill=STILL, k=0.9, width=0.8)
        for j in range(12):
            a = 10.55 + 2 * h * j / 12
            rect(c, a, y, a + 2 * h / 12 + 0.01, y + 1.3, colour=None, fill=HEAT, k=min(0.35 + 0.05 * j, 0.95), width=0, layer=MAIN)
        words(c, 12.6 if h < 1 else 12.85, y + 1.55, name, pos="left" if h > 1 else "center")
