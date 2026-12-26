"""T1, Chapter 11, Section 5, check question. One number has become a tenth larger. Which one?"""

from _t1 import MARK, page, tint, words
from _t1_11 import ARGON, NH3, RED, ROUND, SCREW

from chb.figlib import FULL, figure

H = 2.5
V = SCREW["out"]
assert [round(v, 1) for v in V] == [-0.9, -2.0, -7.6]


@figure("t1-11-check-screw", size=(FULL, H), kind="graph",
        alt="Three bars that all go to the left: ammonia -0.9 percent, recycle -2.0 percent, argon before the reactor -7.6 percent. On the right a question mark and the list of the four numbers: fresh gas, what reacts in one pass, what leaves at the split, argon in the fresh gas.")
def way(c):
    page(c, FULL, H)
    x, per = 7.9, 0.4
    for i, (v, name, colour) in enumerate(zip(V, ("ammonia", "recycle", "argon before the reactor"), (NH3, ROUND, ARGON))):
        y = 4.75 - 1.35 * i
        c.path([(x, y - 0.33), (x + per * v, y - 0.33), (x + per * v, y + 0.33), (x, y + 0.33)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.45))
        words(c, x + per * v - 0.15, y, f"−{-v:.1f}", pos="left", gap=0, colour=colour)
        words(c, 0.2, y, name, pos="right", gap=0, colour=colour)
    c.segment((x, 1.3), (x, 5.5), width=0.9, layer=MARK)
    words(c, 6.3, 0.7, "change in percent", colour="mutedtext")
    words(c, 8.9, 5.4, "a tenth more of what?", pos="right", gap=0, colour=RED)
    for i, t in enumerate(("fresh gas", "what reacts in one pass", "what leaves at the split", "argon in the fresh gas")):
        c.path([(8.95, 4.45 - 0.85 * i), (9.23, 4.45 - 0.85 * i), (9.23, 4.73 - 0.85 * i), (8.95, 4.73 - 0.85 * i)], closed=True, color=RED, width=1.0, fill="white")
        words(c, 9.4, 4.59 - 0.85 * i, t, pos="right", gap=0)
