"""P7, Chapter 13, fig:pwr-inside-a-fuel-cell. One cell of a stack, cut open."""

import random

from _p7_13 import BACK, MARK, METAL, STRUT, WATER, box, electron, ion, lamp, page, tint

from chb.figlib import FULL, figure

Y0, Y1 = 1.6, 5.4
WALL = (6.13, 7.33)
GAS = "#0F766E"
AIR = "#DC2626"


@figure("p7-13-inside-a-fuel-cell", size=(FULL, 3.2), kind="apparatus",
        alt="From left to right: a plate with three channels for hydrogen, a felt of thin fibres, a layer of small dark grains, a wall, a second layer of grains, a second felt, and a plate with channels for air. Positive ions cross the wall to the right. "
            "Electrons go up from the left plate, round through a lamp and down to the right plate. Water leaves at the right.")
def cut(c):
    page(c, FULL, 3.2)
    rnd = random.Random(7)
    for side in (-1, 1):
        def x(d, side=side):
            return 6.73 + side * d
        lo, hi = sorted((x(2.75), x(4.3)))
        box(c, lo, Y0, hi, Y1, colour=METAL, fill=tint(METAL, 0.55), layer=BACK)
        for y in (2.0, 3.2, 4.4):
            a, b = sorted((x(2.75), x(3.55)))
            box(c, a, y, b, y + 0.65, colour=METAL, fill="white", width=0.6)
        lo, hi = sorted((x(0.95), x(2.75)))
        box(c, lo, Y0, hi, Y1, colour="muted", fill="#F6F6F4", width=0.5, layer=BACK)
        for _ in range(46):
            u, y = lo + 0.05 + 1.7 * rnd.random(), Y0 + 0.1 + 3.6 * rnd.random()
            du, dy = 0.55 * (rnd.random() - 0.5), 0.9 * (rnd.random() - 0.5)
            c.segment((min(max(u - du, lo), hi), min(max(y - dy, Y0), Y1)), (min(max(u + du, lo), hi), min(max(y + dy, Y0), Y1)), color="muted", width=0.6)
        for k in range(26):
            c.circle((x(0.66 + 0.18 * (k % 2) + 0.05 * rnd.random()), Y0 + 0.12 + 0.143 * k), 0.085, color=None, fill="ink", layer=MARK)
    box(c, WALL[0], Y0, WALL[1], Y1, colour=WATER, fill=tint(WATER, 0.8), layer=BACK)
    for y in (2.35, 3.5, 4.65):
        ion(c, 6.42, y, 1, 0.17)
        c.arrow((6.62, y), (7.22, y), width=1.2, layer=MARK)
    # outside
    left, right = 6.73 - 3.9, 6.73 + 3.9
    c.path([(left, Y1), (left, 6.55), (right, 6.55), (right, Y1)], width=1.0)
    lamp(c, 6.73, 6.55, 0.3)
    electron(c, 4.0, 6.55, 0.15)
    c.arrow((4.25, 6.55), (5.1, 6.55), width=1.4, layer=MARK)
    electron(c, 8.6, 6.55, 0.15)
    c.arrow((8.85, 6.55), (9.7, 6.55), width=1.4, layer=MARK)
    c.text((4.5, 6.75), STRUT + "electrons", pos="above", gap=1)
    for x0, x1, y, words, colour, at in ((1.25, 3.75, 3.52, "hydrogen", GAS, 1.2), (12.2, 9.7, 4.72, "air", AIR, 12.25), (9.7, 12.2, 2.32, "water", WATER, 12.25)):
        c.arrow((x0, y), (x1, y), width=1.5, color=colour, layer=MARK)
        if at < 6:
            c.text((0.2, y + 0.35), STRUT + words, pos="right", gap=0)
        else:
            c.text((at, y), STRUT + words, pos="right", gap=2)
    for x0, words in ((3.2, "plate"), (4.88, "felt"), (6.73, "wall"), (8.58, "felt"), (10.25, "plate")):
        c.text((x0, 1.35), STRUT + words, pos="below", gap=1)
    for s in (-1, 1):
        c.segment((6.73 + s * 0.78, Y0 + 0.05), (6.73 + s * 0.3, 0.72), color="muted", width=0.5, layer=MARK)
    c.text((6.73, 0.72), STRUT + "grains of platinum", pos="below", gap=1)
