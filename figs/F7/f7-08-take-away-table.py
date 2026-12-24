"""F7, Chapter 8, fig:wig-take-away. From nine movements of water to three vibrations, line by line."""

import numpy as np
from _f7 import SAME, TURN, colour, group, move, page
from _f7_08 import HEAD, STRETCH, WATER, counted, fall, rows, square, tint, whole

from chb.figlib import FULL, figure


@figure("f7-08-take-away-table", size=(FULL, 2.3), kind="drawing",
        alt="A table for water with the moves E, C2, sigma x z and sigma y z. All movements: 9, minus 1, 1, 3, that is 3 A1, A2, 2 B1, 3 B2. Take away travel: 3, minus 1, 1, 1, that is A1, B1, B2. Take away turning: 3, minus 1, minus 1, minus 1, that is A2, B1, B2. What is left: 3, 1, 1, 3, that is 2 A1 and B2.")
def take_away(c):
    page(c, FULL, 2.3)
    n = counted("C2v", WATER)
    assert np.allclose(np.array(n["all"]) - n["times"] - n["turn"], n["vib"]) and rows(fall("C2v", n["vib"])) == rows({"A1": 2, "B2": 1})
    c.label((1.6, 5.35), group("C2v"), pos="center")
    for k, (_, name) in enumerate(HEAD["C2v"]):
        c.label((4.75 + 1.35 * k, 5.35), move(name), pos="center", color=colour(name))
    lines = (("all movements", "all", None, 0), ("travel", "times", SAME, 1), ("turning", "turn", TURN, 2), ("vibrations", "vib", STRETCH, 3))
    for words, key, color, i in lines:
        y = 4.4 - 1.05 * i
        if color:
            square(c, (0.35, y - 0.42), (13.1, y + 0.42), color=None, fill=tint(color, 0.88))
        c.text((0.85, y), words, pos="right", gap=0)
        if i in (1, 2):
            c.label((0.6, y), "-", pos="center")
        for k, v in enumerate(n[key]):
            c.label((4.75 + 1.35 * k, y), whole(v), pos="center")
        c.label((9.95, y), rows(n["rows"][("all", "times", "turn", "vib").index(key)]), pos="right", gap=0)
    for y, width in ((4.93, 0.8), (1.77, 1.1)):
        c.segment((0.35, y), (13.1, y), width=width)
