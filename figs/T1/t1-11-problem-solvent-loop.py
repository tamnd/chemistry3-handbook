"""T1, Chapter 11, problem. The solvent of an oil mill goes round between the seeds and the still."""

from _t1 import MARK, arrow, page, tint, words
from _t1_05 import block
from _t1_11 import ARGON, GREY, REACT, RED, ROUND

from chb.figlib import FULL, figure

H = 2.8


@figure("t1-11-problem-solvent-loop", size=(FULL, H), kind="drawing",
        alt="Two boxes, wash and still. Seeds with 4.0 kg of oil in each hour go into the wash from the left, and washed seeds leave it below. Solvent with oil goes from the wash to the still. Oil leaves the still to the right. The solvent, 500 kg in each hour, goes back over the top from the still to the wash, and a question mark asks how much oil it still carries.")
def way(c):
    page(c, FULL, H)
    y, a, b = 3.3, 4.4, 9.2
    block(c, a, y, "wash", 2.0, 1.4)
    block(c, b, y, "still", 2.0, 1.4)
    arrow(c, [(0.4, y), (a - 1.0, y)], colour=ARGON)
    for dx, dy in ((0, 0), (0.42, 0.05), (0.21, 0.27)):
        c.path([(0.75 + dx + 0.2 * p, y + 1.35 + dy + 0.12 * q) for p, q in ((-1, 0), (-0.4, 0.9), (0.5, 0.8), (1, 0), (0.5, -0.8), (-0.4, -0.9))], closed=True, color=ARGON, width=0.9, fill=tint(ARGON, 0.55), smooth=True, layer=MARK)
    words(c, 1.75, y + 0.75, "pressed seeds", colour=ARGON)
    words(c, 1.75, y - 0.4, "4.0 kg of oil", colour=ARGON)
    words(c, 1.75, y - 0.8, "in each hour", colour=ARGON)
    arrow(c, [(a, y - 0.7), (a, 1.0)], colour=GREY)
    words(c, a + 0.2, 1.35, "washed seeds", pos="right", gap=0, colour="mutedtext")
    arrow(c, [(a + 1.0, y), (b - 1.0, y)], colour=REACT, width=1.8)
    words(c, (a + b) / 2, y - 0.4, "solvent", colour=REACT)
    words(c, (a + b) / 2, y - 0.8, "and oil", colour=REACT)
    arrow(c, [(b + 1.0, y), (13.1, y)], colour=ARGON)
    words(c, 11.75, y + 0.4, "oil", colour=ARGON)
    arrow(c, [(b, y + 0.7), (b, 5.9), (a, 5.9), (a, y + 0.7)], "round", width=1.8)
    words(c, (a + b) / 2, 6.3, "500 kg of solvent in each hour", colour=ROUND)
    words(c, (a + b) / 2, 5.5, "how much oil is left in it?", colour=RED)
