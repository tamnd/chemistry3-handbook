"""P2, Chapter 10, fig:sto-lab-setup. The seven cups of the home lab with the eggshell. Not to one scale."""

import math

from _p2_10 import BACK, CLEAR, STONE, STONE_LINE, tint
from _p2_10_lab import HOURS

from chb.figlib import FULL, figure

VINEGAR = "#EFE3B8"


def cup(c, x, y, w, h, level, fill):
    c.path([(x, y), (x + w, y), (x + w, y + level), (x, y + level)], closed=True, color=None, fill=fill, layer=BACK)
    c.path([(x - 0.06, y + h), (x, y), (x + w, y), (x + w + 0.06, y + h)], width=1.1)


def flakes(c, spots, s=0.32):
    for k, (x, y) in enumerate(spots):
        d = 0.1 if k % 2 else -0.08
        c.path([(x - s, y - 0.06), (x - 0.4 * s, y + 0.13 + d / 3), (x + s, y + 0.1 + d), (x + 0.6 * s, y - 0.08)], closed=True,
               color=STONE_LINE, width=0.7, fill=STONE)


def bubbles(c, spots, r=0.09):
    for p in spots:
        c.circle(p, r, color="muted", width=0.6, fill="white")


@figure("p2-10-lab-setup", size=(FULL, 3.3), kind="apparatus",
        alt="Upper row: two eggs, pieces of shell, a pocket scale with a paper on it that shows 1.00 g, safety glasses. "
            "Then a cup A with plain water and a cup B with sparkling water, each with shell pieces, B with bubbles. Lower row: five small cups with vinegar and shell, "
            "marked 1, 2, 4, 8 and 24 hours, and a paper with dry pieces. No cup has a lid.")
def lab_setup(c):
    y = 5.4
    for x in (0.9, 2.3):
        egg = [(math.cos(k * math.pi / 18), math.sin(k * math.pi / 18)) for k in range(36)]
        c.path([(x + 0.6 * a * (1 - 0.14 * b), y + 0.72 + 0.8 * b) for a, b in egg], closed=True, color=STONE_LINE, width=0.9,
               fill="#F3E3CF")
    c.text((1.6, y - 0.55), "two boiled eggs")
    flakes(c, ((5.1, y + 0.2), (5.9, y + 0.1), (6.7, y + 0.25), (5.5, y + 0.65), (6.3, y + 0.7), (5.9, y + 1.15)))
    c.text((5.9, y - 0.55), "shell, no skin")
    c.rounded_rect(8.7, y - 0.05, 11.7, y + 0.6, 0.1, width=0.9, fill=tint("#5A6470", 0.7))
    c.path([(9.65, y + 0.12), (10.75, y + 0.12), (10.75, y + 0.45), (9.65, y + 0.45)], closed=True, width=0.4, fill="white")
    c.segment((8.9, y + 0.7), (11.5, y + 0.7), width=1.4)
    flakes(c, ((9.7, y + 0.85), (10.5, y + 0.85), (10.1, y + 1.1)))
    c.text((10.2, y - 0.55), "pocket scale")
    for x in (13.4, 14.6):
        c.rounded_rect(x, y + 0.2, x + 1.0, y + 0.9, 0.25, width=1.0, fill="white")
    c.segment((14.4, y + 0.6), (14.6, y + 0.6), width=1.2)
    c.text((14.5, y - 0.55), "safety glasses")
    for x, words, gas in ((17.8, "A, water", False), (21.9, "B, sparkling", True)):
        cup(c, x, y, 2.5, 2.7, 1.9, CLEAR)
        flakes(c, ((x + 0.5, y + 0.12), (x + 1.25, y + 0.14), (x + 1.95, y + 0.12), (x + 0.9, y + 0.36), (x + 1.6, y + 0.38)))
        if gas:
            bubbles(c, ((x + 0.4, y + 0.9), (x + 0.9, y + 1.4), (x + 1.4, y + 0.8), (x + 1.8, y + 1.5), (x + 2.1, y + 0.9), (x + 1.2, y + 1.7)))
        c.text((x + 1.25, y - 0.55), words)
    y = 0.9
    for k, t in enumerate(HOURS):
        x = 0.4 + 3.1 * k
        cup(c, x, y, 1.9, 1.9, 1.15, VINEGAR)
        spots = ((x + 0.5, y + 0.1), (x + 1.35, y + 0.12))
        flakes(c, spots if t < 24 else ())
        if t < 24:
            bubbles(c, ((x + 0.4, y + 0.6), (x + 0.8, y + 0.85), (x + 1.2, y + 0.5), (x + 1.55, y + 0.9)), 0.08)
        c.text((x + 0.95, y - 0.55), f"{t} h")
    c.text((7.55, y - 1.3), "five small cups with vinegar")
    c.path([(17.3, y - 0.05), (24.2, y - 0.05), (24.9, y + 1.5), (18.0, y + 1.5)], closed=True, color="muted", width=0.8, fill="white")
    for k in range(5):
        flakes(c, ((19.0 + 1.15 * k, y + 0.9),), 0.34 - 0.06 * k)
        c.text((18.6 + 1.15 * k, y + 0.35), str(HOURS[k]))
    c.text((21.1, y - 0.55), "dry one day on paper")
