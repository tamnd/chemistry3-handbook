"""B3, Chapter 7, fig:rnp-lariat. The intron of the entry 4R0D as a band through its phosphorus atoms, with the branch at A 615. The moving figure is interactive/turn-the-lariat."""

import math

from _b3 import page
from _b3_01 import lines, words
from _b3_07 import BRANCH, INKS, INTRON
from _b3_07_space import ball, band, paint, rows, turned
from chb.figlib import FULL, figure

TURN, TILT = 20, 0


@figure("b3-07-turn-the-lariat", size=(FULL, 3.6), aspect="auto", kind="molecule-3d",
        alt="A long brown band wound into a ball with many short helices that stick out. A red ball marks the letter A 615, and beside it the blue beginning of the chain comes near. A short green band with the two joined exons lies in the middle.")
def turn_the_lariat(c):
    page(c, FULL, 3.6)
    data = rows("lariat")
    one = [(k[1], turned(p, TURN, TILT)) for k, p in data.items() if k[0] == "A" and k[3] == "P"]
    two = [(k[1], turned(p, TURN, TILT)) for k, p in data.items() if k[0] == "B" and k[3] == "P"]
    if len(one) != 617 or math.dist(dict(one)[1], turned(data["A", 615, "A", "O2'"], TURN, TILT)) > 1.8:
        raise ValueError("the branch does not hold the first phosphorus atom")
    def pale(z):
        return max(0.0, min(0.6, 0.3 - z / 130))
    parts = band(one, INTRON, 2.0, pale) + band(two, INKS["exon 1"], 3.0)
    parts += [(z + 0.4, k, a, b, "#1D4ED8", 3.0) for z, k, a, b, *_ in band([q for q in one if q[0] <= 12], INTRON, 3.0)]
    hot = dict(one)[615]
    parts.append(ball(hot, 0.17, BRANCH, "white"))
    x, y, s = 6.4, 4.6, 0.062
    paint(c, parts, x, y, s)
    p = (x + s * hot[0], y + s * hot[1])
    c.segment((p[0] + 0.15, p[1] + 0.1), (11.3, 2.35), color=BRANCH, width=1.0)
    lines(c, 11.35, 2.35, ("the branch,", "letter A 615"), "right", BRANCH)
    for k, (ink, t) in enumerate(((INTRON, "the intron, 622 letters"), ("#1D4ED8", "its first 12 letters"), (INKS["exon 1"], "the joined exons"))):
        c.segment((0.3, 8.7 - 0.5 * k), (0.8, 8.7 - 0.5 * k), color=ink, width=3.0)
        words(c, 0.95, 8.7 - 0.5 * k, t, "right")
    c.segment((10.0, 0.5), (10.0 + 50 * s, 0.5), width=1.2)
    words(c, 10.0 + 25 * s, 0.8, "5 nm")
