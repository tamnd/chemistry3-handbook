"""P5, Chapter 9, fig:cfl-check-structure. Five things and one test for each, for a question."""

import math

from _p5_09 import FULL, GREY, W, WAVES, colour, figure, film, page, say, tint

H = 2.4


@figure("p5-09-check-dye-or-structure", size=(FULL, H), kind="drawing",
        alt="Five things in a row, each with the result of one test. A glass of orange juice: orange from each side. A pane of green glass: green from each side. A spot of oil on a wet street with rings of colour: the rings move when your head moves. A blue feather: ground to a powder it is brown. A shining disc: the colours run when it turns.")
def draw(c):
    page(c, FULL, H)
    xs = [1.4 + 2.67 * k for k in range(5)]
    y = 3.9
    # juice
    x = xs[0]
    c.polygon([(x - 0.62, y + 0.75), (x + 0.62, y + 0.75), (x + 0.5, y - 1.0), (x - 0.5, y - 1.0)], color=None, width=0, fill="#F6A32C")
    c.path([(x - 0.68, y + 1.15), (x - 0.5, y - 1.0), (x + 0.5, y - 1.0), (x + 0.68, y + 1.15)], color=GREY, width=1.3)
    # glass
    x = xs[1]
    c.polygon([(x - 0.75, y - 0.95), (x + 0.45, y - 0.95), (x + 0.75, y + 1.05), (x - 0.45, y + 1.05)], color="#2F6B3A", width=1.2, fill="#8FCB9B")
    c.segment((x - 0.35, y - 0.3), (x + 0.1, y + 0.6), color="white", width=1.6)
    # oil: rings of films from 480 nm in the middle to 90 nm at the edge
    x = xs[2]
    c.path([(x + 1.15 * math.cos(t / 10) * (1 + 0.05 * math.sin(3 * t / 10)), y + 0.95 * math.sin(t / 10)) for t in range(63)], closed=True, color=None, width=0, fill="#4B5563")
    n = 18
    for k in range(n):
        r = 1 - k / n
        thick = 90 + 390 * (1 - r)
        c.path([(x + 1.0 * r * math.cos(t / 10), y + 0.8 * r * math.sin(t / 10)) for t in range(63)], closed=True, color=None, width=0, fill=colour(film(WAVES, thick) * 0.9 + 0.05))
    # feather
    x = xs[3]
    c.path([(x - 0.35 + 0.95 * t / 20 + 0.36 * math.sin(math.pi * t / 20) ** 0.7, y - 0.85 + 1.95 * t / 20 - 0.2 * math.sin(math.pi * t / 20)) for t in range(21)]
           + [(x - 0.35 + 0.95 * t / 20 - 0.36 * math.sin(math.pi * t / 20) ** 0.7, y - 0.85 + 1.95 * t / 20 + 0.2 * math.sin(math.pi * t / 20)) for t in range(20, -1, -1)], closed=True, color="#1E4E9C", width=0.9, fill="#4C86E0")
    c.segment((x - 0.6, y - 1.2), (x + 0.5, y + 0.95), color="#1E3A6E", width=1.0)
    for t in (0.25, 0.4, 0.55, 0.7):
        a, b = x - 0.35 + 0.95 * t, y - 0.85 + 1.95 * t
        c.segment((a, b), (a + 0.36, b + 0.08), color="#1E4E9C", width=0.6)
        c.segment((a, b), (a - 0.22, b + 0.34), color="#1E4E9C", width=0.6)
    # disc
    x = xs[4]
    c.circle((x, y), 1.0, color=GREY, width=1.1, fill="#D9DCE1", layer=1)
    for k, col in enumerate(("#4C5BEE", "#1FA7D8", "#36B34A", "#E3C81A", "#EE7A1C", "#D13A1C")):
        for base in (20, 200):
            a, b = math.radians(base + 8 * k), math.radians(base + 8 * k + 8.5)
            c.polygon([(x + 0.35 * math.cos(a), y + 0.35 * math.sin(a)), (x + 0.96 * math.cos(a), y + 0.96 * math.sin(a)), (x + 0.96 * math.cos(b), y + 0.96 * math.sin(b)), (x + 0.35 * math.cos(b), y + 0.35 * math.sin(b))], color=None, width=0, fill=tint(col, 0.25))
    c.circle((x, y), 0.3, color=GREY, width=0.9, fill="white")
    for x, words in zip(xs, (("orange juice", "orange from", "each side"), ("green glass", "green from", "each side"), ("spot of oil", "the rings move", "with your head"), ("blue feather", "as a powder:", "brown"), ("shining disc", "it turns, and the", "colours run")), strict=True):
        say(c, x, 2.35, words[0], pos="center")
        for k, t in enumerate(words[1:]):
            say(c, x, 1.75 - 0.42 * k, t, pos="center", size="footnotesize", color="mutedtext")
    c.segment((0.4, 2.06), (W - 0.4, 2.06), color="mutedtext", width=0.4)
