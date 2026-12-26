"""P5, Chapter 9, fig:cfl-three-without. Sky, film and milk: light is sorted or thrown about, and none is lost."""

import math
import random

from _p5_09 import FULL, GREY, WAVES, colour, figure, film, page, say, tint, visible

H = 2.6
BLUE, RED = visible(460), visible(650)


@figure("p5-09-three-colours-without-a-dye", size=(FULL, H), kind="drawing",
        alt="Three panels. Sky: white light comes from the left, and small gas molecules throw blue light to all sides, while the red goes on. Film: light turns back at the upper and at the lower face of a thin film, and the two rays leave side by side. Milk: small drops throw blue, green and red light about in all directions.")
def draw(c):
    page(c, FULL, H)
    for k, t in enumerate(("sky", "film of soap", "milk")):
        say(c, 2.3 + 4.45 * k, 6.15, t, pos="center")
    for k in range(3):
        x = 0.35 + 4.45 * k
        c.polygon([(x, 1.35), (x + 3.9, 1.35), (x + 3.9, 5.75), (x, 5.75)], color="mutedtext", width=0.6, fill=(tint("#83ADFF", 0.75), "white", "#FFFFFF")[k], layer=0)
    # sky
    for y, col in ((3.95, BLUE), (3.55, visible(540)), (3.15, RED)):
        c.segment((0.35, y), (2.1, y), color=col, width=1.6)
    c.arrow((2.1, 3.15), (4.2, 3.15), color=RED, width=1.6)
    c.arrow((2.1, 3.55), (4.2, 3.55), color=visible(540), width=1.0)
    for a, b in ((1.95, 3.95), (3.1, 4.7), (1.2, 2.2), (3.4, 2.1)):
        for d in (-0.12, 0.12):
            c.circle((a + d, b), 0.13, color="#9B2C2C", width=0.5, fill=tint("#C53030", 0.5))
    for q in (55, 115, 250, 305):
        c.arrow((1.95 + 0.35 * math.cos(math.radians(q)), 3.95 + 0.3 * math.sin(math.radians(q))), (1.95 + 1.3 * math.cos(math.radians(q)), 3.95 + 1.25 * math.sin(math.radians(q))), color=BLUE, width=1.3)
    # film
    x, lo, hi = 4.8, 2.35, 3.35
    c.polygon([(x, lo), (x + 3.9, lo), (x + 3.9, hi), (x, hi)], color=GREY, width=0.8, fill=colour(film(WAVES, 300) * 0.6 + 0.4))
    c.arrow((x + 0.45, 5.4), (x + 1.45, hi), width=1.3)
    c.arrow((x + 1.45, hi), (x + 2.45, 5.4), color=visible(532), width=1.3)
    c.segment((x + 1.45, hi), (x + 1.8, lo), width=0.9)
    c.segment((x + 1.8, lo), (x + 2.15, hi), width=0.9)
    c.arrow((x + 2.15, hi), (x + 3.15, 5.4), color=visible(532), width=1.3)
    # milk
    dice, seen = random.Random(11), []
    x = 9.25
    while len(seen) < 15:
        p, r = (dice.uniform(x + 0.35, x + 3.55), dice.uniform(1.7, 4.3)), dice.uniform(0.14, 0.27)
        if all(math.dist(p, q) > r + s + 0.16 for q, s in seen):
            seen.append((p, r))
            c.circle(p, r, color=GREY, width=0.8, fill="#F4F5F7")
    for col, pts in ((BLUE, ((0.5, 5.5), (0.95, 3.9), (0.3, 3.1), (0.75, 4.6), (0.9, 5.5))), (visible(540), ((1.5, 5.5), (1.75, 3.55), (2.4, 3.2), (2.0, 4.5), (2.1, 5.5))), (RED, ((2.6, 5.5), (2.75, 2.9), (3.3, 3.5), (3.1, 4.6), (3.35, 5.5)))):
        w = [(x + a, b) for a, b in pts]
        for a, b in zip(w[:-2], w[1:-1], strict=True):
            c.segment(a, b, color=col, width=1.2)
        c.arrow(w[-2], w[-1], color=col, width=1.2)
    for k, words in enumerate((("short waves are thrown", "to the side more often"), ("two reflections add up", "or cancel each other"), ("all waves are thrown", "about: white"))):
        for j, t in enumerate(words):
            say(c, 2.3 + 4.45 * k, 0.95 - 0.42 * j, t, pos="center", size="small", color="mutedtext")
