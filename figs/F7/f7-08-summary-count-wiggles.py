"""F7, Chapter 8, fig:wig-summary. The way from the shape of ammonia to the rows of its vibrations."""

from _f7 import SAME, TURN, colour, group, move, page
from _f7_08 import AMMONIA, HEAD, RIGHT, STRETCH, ball_and_stick, counted, rows, tint, square, whole

from chb.figlib import FULL, figure

LINES = (("atoms that stay", "stay", RIGHT), ("number of the move", "times", None), ("all movements", "all", None), ("take travel away", "times", SAME), ("take turning away", "turn", TURN),
         ("vibrations", "vib", STRETCH))


@figure("f7-08-summary-count-wiggles", size=(FULL, 2.6), kind="drawing",
        alt="Left, ammonia. An arrow leads to a table with the moves E, C3 and sigma v. Atoms that stay: 4, 1, 2. Number of the move: 3, 0, 1. All movements: 12, 0, 2. Take travel away: 3, 0, 1. Take turning away: 3, 0, minus 1. Vibrations: 6, 0, 2. An arrow leads to the result: 2 A1 plus 2 E, six vibrations at four places.")
def summary(c):
    page(c, FULL, 2.6)
    n = counted("C3v", AMMONIA)
    ball_and_stick(c, (18, 24, 1.15, (1.6, 3.9)), "NHHH", AMMONIA, [(0, i) for i in (1, 2, 3)])
    c.label((1.6, 2.1), group("C3v"), pos="center")
    c.arrow((2.95, 3.6), (3.6, 3.6), color="muted", width=1.4)
    for k, (many, name) in enumerate(HEAD["C3v"]):
        c.label((7.35 + 1.0 * k, 6.05), move(name, many), pos="center", color=colour(name))
    for i, (words, key, color) in enumerate(LINES):
        y = 5.3 - 0.86 * i
        if color:
            square(c, (3.85, y - 0.36), (9.95, y + 0.36), color=None, fill=tint(color, 0.86))
        c.text((4.0, y), words, pos="right", gap=0, size="small")
        for k, v in enumerate(n[key]):
            c.label((7.35 + 1.0 * k, y), whole(v), pos="center")
    c.segment((3.85, 5.68), (9.95, 5.68), width=0.8)
    c.arrow((10.1, 1.0), (10.6, 1.9), color="muted", width=1.4)
    c.label((11.8, 3.5), rows(n["rows"][3]), pos="center", color=STRETCH)
    c.text((11.8, 2.75), "6 vibrations", size="small")
    c.text((11.8, 2.25), "at 4 places", size="small")
    assert sum(n["rows"][3].values()) == 4 and round(n["vib"][0]) == 6
