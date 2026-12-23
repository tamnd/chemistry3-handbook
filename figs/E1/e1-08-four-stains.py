"""E1, Chapter 8, fig:lau-shirt. A shirt with stains of butter, blood, tea and sand, and what each is made of."""

import math

from _e1 import page
from _e1_08 import BLOOD, BUTTER, SAND, STRUT, TEA, shirt, stain

from chb.figlib import FULL, figure

COLOURS = "real"
WORDS = (("butter", "fat: water runs off it", BUTTER, (-0.42, 1.6), 5.2, -1), ("blood", "protein: hard in the fibre", BLOOD, (0.62, 1.75), 5.2, 1),
         ("tea", "a colour, and very little of it", TEA, (-0.5, 0.65), 1.9, -1), ("sand", "stone: nothing dissolves it", SAND, (0.5, 0.45), 1.9, 1))


@figure("e1-08-four-stains", size=(FULL, 2.75), kind="drawing",
        alt="A white shirt with four stains and a line from each to its name: butter is fat, blood is protein, tea is a little of a coloured "
            "substance, and sand is stone.")
def stains(c):
    page(c, FULL, 2.75)
    x0, y0, s = 6.73, 0.5, 2.4
    shirt(c, x0, y0, s, fill="#FBFBFC", width=1.3)
    for k, (name, words, colour, (u, v), y, side) in enumerate(WORDS):
        p = (x0 + s * u, y0 + s * v)
        if name == "sand":
            for i in range(26):
                a = i * 2.39996
                q = 0.075 * i ** 0.58
                c.circle((p[0] + 1.35 * q * math.cos(a), p[1] + q * math.sin(a)), 0.05, color=colour, fill=colour, width=0.3)
        else:
            stain(c, p, 0.42, colour, seed=k + 2)
        end = (x0 + side * 3.45, y)
        c.segment((p[0] + side * 0.62, p[1]), end, color="muted", width=0.6)
        a, *b = words.split(": ") if ": " in words else words.split(", ")
        for j, t in enumerate([name, a, *b]):
            c.text((end[0] + side * 0.12, y + 0.45 - 0.45 * j), STRUT + t, pos="right" if side > 0 else "left", gap=0, color="mutedtext" if j else "ink")
