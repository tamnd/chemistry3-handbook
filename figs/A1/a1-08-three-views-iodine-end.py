"""A1, Chapter 8, fig:rdx-three-views. The last drop: the blue goes away, the iodine leaves the coil and becomes iodide, and the equation."""

import math

from _a1_08 import BLUE, STRUT, TITRANT, W, equation, flask, frame, iodide, iodine, page, thio

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.7
SUM = equation({"I2": 1, "S2O3^2-": 2}, {"I^-": 2, "S4O6^2-": 1})


def coil(c, x0, y, turns, step=0.52, r=0.42, inside=0):
    """A coil that lies on its side, with `inside` molecules of iodine in its tunnel."""
    def at(t):
        return x0 + step * t / (2 * math.pi) + 0.12 * math.sin(t), y + r * math.cos(t)
    for front in (False, True):
        for k in range(turns):
            a = 2 * math.pi * k + (0 if front else math.pi)
            c.path([at(a + math.pi * j / 16) for j in range(17)], color="#4F7A3A" if front else "#B5CBA8", width=2.6 if front else 1.9)
        if not front:
            for j in range(inside):
                iodine(c, x0 + 0.45 + 0.72 * j, y, 0.17)


@figure("a1-08-three-views-iodine-end", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three views. What you see: a blue flask, one drop, and a clear flask. What the particles do: iodine in a coil of starch meets two thiosulfate ions, and "
            "the coil is empty beside two iodide ions. What the symbols say: one iodine and two thiosulfates become two iodides and one tetrathionate.")
def views(c):
    page(c, FULL, H)
    for a, b, head, foot in ((0.1, 3.8, "What you see", "one drop later"), (4.0, 9.0, "What the particles do", "the coil lets the iodine go"),
                             (9.2, W - 0.1, "What the symbols say", "two for each iodine")):
        frame(c, a, 0.85, b, 6.05, head, foot)
    flask(c, 1.05, 2.35, 1.2, 0.55, BLUE)
    flask(c, 2.85, 2.35, 1.2, 0.55, "#EDF4F7")
    c.arrow((1.7, 3.1), (2.2, 3.1), width=1.0)
    coil(c, 4.45, 5.05, 5, inside=1)
    thio(c, 7.75, 5.3, 0.2)
    thio(c, 8.35, 4.95, 0.2)
    c.arrow((6.5, 4.25), (6.5, 3.55), width=1.0)
    coil(c, 4.45, 2.75, 5)
    iodide(c, 7.75, 2.95, 0.18)
    iodide(c, 8.35, 2.6, 0.18)
    c.text((8.05, 4.35), STRUT + "thiosulfate", color=TITRANT)
    c.text((8.05, 1.95), STRUT + "iodide", color="mutedtext")
    c.text((5.75, 1.6), STRUT + "starch", color="mutedtext")
    left, right = SUM.strip("$").split("\\rightarrow")
    c.text((11.28, 4.5), f"${left}$")
    c.arrow((11.28, 4.05), (11.28, 3.35), width=1.0)
    c.text((11.28, 2.9), f"${right}$")
