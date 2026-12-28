"""B3, Chapter 13, fig:sqc-check-dots. Three dots in five rounds: GATTC, CCGAT, and one with two colours from the second round on. Invented."""

import math

from _b3 import note
from _b3_01 import words
from _b3_12 import page
from _b3_strand import FILL
from chb.figlib import FULL, figure

LIGHT = {**FILL, "A": "#22A35A"}
SIDE, PLACES = 2.35, {"1": (0.6, 1.7), "2": (1.75, 1.45), "3": (0.95, 0.6)}
TEXTS = {"1": ("GATTC",), "2": ("CCGAT",), "3": ("TACGA", "TGACC")}


@figure("b3-13-check-dots", size=(FULL, 1.9), aspect="auto", kind="particles",
        alt="Five dark squares for the rounds 1 to 5, each with three dots with the numbers 1, 2 and 3. Dot 1 is yellow, green, red, red, blue. Dot 2 is blue, blue, yellow, green, red. Dot 3 is red in the first round. From the second round on one half of it has one colour and the other half has another one.")
def check_dots(c):
    page(c, FULL, 1.9)
    for r in range(5):
        x, y = 0.1 + 2.75 * r, 1.25
        c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], fill="#111827", color=None)
        words(c, x + SIDE / 2, y + SIDE + 0.3, f"round {r + 1}")
        for name, (u, v) in PLACES.items():
            now = [LIGHT[t[r]] for t in TEXTS[name]]
            m = (x + u, y + v)
            c.circle(m, 0.27, fill=now[0], color=None)
            if len(set(now)) > 1:
                c.polygon([(m[0] + 0.27 * math.sin(math.pi * k / 16), m[1] + 0.27 * math.cos(math.pi * k / 16)) for k in range(17)], fill=now[1], color=None)
            words(c, m[0] + 0.33, m[1] - 0.24, name, "right", "white")
    for k, a in enumerate("ACGT"):
        c.circle((0.3 + 0.9 * k, 0.5), 0.13, fill=LIGHT[a], color=None)
        words(c, 0.54 + 0.9 * k, 0.5, a, "right")
    note(c, 13.4, 0.5)
