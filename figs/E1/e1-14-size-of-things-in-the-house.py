"""E1, Chapter 14, fig:day-sizes. Eight sizes of the house on a line where each step is a factor of ten."""

import math

from _e1 import page
from _e1_14 import say

from chb.figlib import FULL, figure

THINGS = (("ball of soap tails", 3.02e-9, "3 nm", -1), ("skin of a steel pan", 4.85e-9, "5 nm", 1), ("wave of blue light", 450e-9, "450 nm", 1), ("dry paint", 0.040e-3, "0.040 mm", -1),
          ("hair", 0.070e-3, "0.070 mm", 1), ("limescale of a year", 0.9e-3, "0.9 mm", -1), ("orange", 0.08, "8 cm", 1), ("height of a room", 2.5, "2.5 m", -1))
MARKS = ((-9, "1 nm", -1), (-6, "0.001 mm", -1), (-3, "1 mm", 1), (0, "1 m", 1))   # the last number: under the line or over it


@figure("e1-14-size-of-things-in-the-house", size=(FULL, 2.1), kind="graph",
        alt="A line on which each step is ten times the step before, from 1 nanometre to 10 metres. On it from small to large: a ball of soap tails 3 nm, the skin of a steel pan 5 nm, "
            "the wave of blue light 450 nm, dry paint 0.040 mm, a hair 0.070 mm, the limescale of a year 0.9 mm, an orange 8 cm, the height of a room 2.5 m.")
def sizes(c):
    page(c, FULL, 2.1)
    def at(v):
        return 0.8 + 1.22 * (math.log10(v) + 9.3)
    y = 2.35
    c.segment((0.35, y), (13.15, y), color="ink", width=1.6)
    for p in range(-9, 1):
        c.segment((at(10.0**p), y - 0.12), (at(10.0**p), y + 0.12), color="ink", width=1.0)
    for p, words, side in MARKS:
        say(c, at(10.0**p), y + 0.38 * side, words, "muted")
    for name, v, words, side in THINGS:
        x = at(v)
        end, shift = {"ball of soap tails": (1.0, 0.4), "skin of a steel pan": (1.75, 0.45), "wave of blue light": (0.8, 0.3), "dry paint": (1.0, -0.35),
                      "limescale of a year": (1.0, 0.75)}.get(name, (1.0, 0.0))
        c.segment((x, y), (x, y + side * end), color="#1D4ED8", width=0.8)
        c.circle((x, y), 0.11, color="white", width=0.8, fill="#1D4ED8")
        far = y + side * (end + 0.3)
        say(c, x + shift, far if side > 0 else far - 0.42, words, "#1D4ED8")
        say(c, x + shift, far + 0.42 if side > 0 else far, name)
