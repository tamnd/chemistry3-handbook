"""P2, Chapter 10, fig:sto-opening. Rain, soil, limestone and a cave with a stalactite that drips."""

import math

from _p2_10 import CLEAR, STONE, STONE_LINE, tint

from chb.figlib import BACK, FULL, figure

ROCK = tint(STONE, 0.15)
WATER = "#7FA9C9"


def tooth(x, y, w, h, down=True):
    """A stalactite (down) or a stalagmite with its broad end at y."""
    s = -1 if down else 1
    left = [(x - w * (1 - t / 10) ** (0.55 if down else 0.7), y + s * h * t / 10) for t in range(11)]
    return left + [(2 * x - a, b) for a, b in reversed(left[:-1])]


@figure("p2-10-opening", size=(FULL, 2.9), kind="drawing",
        alt="A cut through a hill. Rain falls on grass and brown soil. Under it is pale limestone with a crack, and in "
            "the limestone a cave. From its roof hang stalactites, a drop falls from the largest one, and a stalagmite "
            "stands under it in a shallow pool.")
def opening(c):
    c.path([(0, 0), (26, 0), (26, 11.2), (0, 11.2)], closed=True, color=None, fill=ROCK, layer=BACK)
    top = [(26 * k / 40, 12.6 + 0.35 * math.sin(k / 5)) for k in range(41)]
    c.path([(0, 11.2), *top, (26, 11.2)], closed=True, color=None, fill="#8A6A4A", layer=BACK)
    c.path(top, color="#4F7F3A", width=2.4)
    for y in (2.2, 4.6, 7.0, 9.4):                                             # beds of the rock
        c.path([(26 * k / 30, y + 0.12 * math.sin(k + y)) for k in range(31)], color=STONE_LINE, width=0.4)
    hall = [(5.6, 1.1), (5.0, 3.0), (5.9, 5.4), (8.0, 6.9), (11.5, 7.5), (15.5, 7.3), (18.6, 6.2), (20.2, 4.2), (20.4, 2.0),
            (19.6, 1.1)]
    c.path(hall, closed=True, color=STONE_LINE, width=0.9, fill="#F7F4EE")
    c.path([(9.6, 1.1), (17.4, 1.1), (16.9, 1.55), (10.2, 1.55)], closed=True, color=None, fill=CLEAR)
    c.segment((10.2, 1.55), (16.9, 1.55), color=WATER, width=1.0)
    c.path([(13.7, 11.3), (13.3, 10.2), (13.6, 9.2), (13.2, 8.3), (13.4, 7.4)], color=WATER, width=2.0)
    for x, w, h in ((13.4, 0.62, 2.5), (9.4, 0.36, 1.3), (10.6, 0.3, 0.9), (17.9, 0.32, 1.0), (18.6, 0.22, 0.6)):
        y = 7.42 if 11 < x < 15 else (7.18 if 10 < x < 16 else 6.95 if x < 10 else 6.5 if x < 18.2 else 6.2)
        c.path(tooth(x, y, w, h), closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    c.path(tooth(13.4, 1.1, 0.95, 1.9, down=False), closed=True, color=STONE_LINE, width=0.8, fill=STONE)
    for y in (4.62, 3.7):
        c.path([(13.4, y + 0.26), (13.52, y), (13.4, y - 0.12), (13.28, y)], closed=True, color=None, fill=WATER)
    for k in range(9):
        x = 1.6 + 2.75 * k
        c.segment((x, 14.6 - 0.3 * (k % 3)), (x - 0.22, 13.8 - 0.3 * (k % 3)), color=WATER, width=1.0)
    c.text((1.0, 11.9), "soil", pos="right", gap=0, color="white")
    c.text((1.0, 8.2), "limestone", pos="right", gap=0)
    c.text((14.5, 9.2), "a crack with water", pos="right", gap=0)
    c.text((14.5, 5.8), "stalactite", pos="right", gap=0)
    c.text((14.5, 2.5), "stalagmite", pos="right", gap=0)
