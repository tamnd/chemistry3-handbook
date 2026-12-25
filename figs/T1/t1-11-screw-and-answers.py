"""T1, Chapter 11, Section 5. Four numbers of the plant, each made one tenth larger, and three answers."""

from _t1 import MARK, page, tint, words
from _t1_11 import ARGON, NH3, ROUND, SCREW

from chb.figlib import FULL, figure

H = 3.35
ROWS = (("feed", ["fresh gas"]), ("share", ["what reacts", "in one pass"]), ("out", ["what leaves", "at the split"]), ("argon", ["argon in the", "fresh gas"]))


def signed(v):
    return "0" if abs(v) < 0.05 else f"{v:+.1f}".replace("-", "−")


@figure("t1-11-screw-and-answers", size=(FULL, H), kind="graph",
        alt="Four rows, one for each number that is made a tenth larger, and three columns of bars in percent: ammonia, recycle, argon before the reactor. Fresh gas: +10, +10, 0. What reacts in one pass: +1.0, -9.4, +8.1. What leaves at the split: -0.9, -2.0, -7.6. Argon in the fresh gas: -0.1, +0.9, +9.2.")
def way(c):
    page(c, FULL, H)
    per = 0.105
    words(c, 1.35, 7.75, ["a tenth more of"], colour="mutedtext")
    for j, (name, colour) in enumerate((("ammonia", NH3), ("recycle", ROUND), ("argon before the reactor", ARGON))):
        x = 4.55 + 3.6 * j
        words(c, x, 7.75, name, colour=colour)
        for i, (key, _) in enumerate(ROWS):
            y, v = 6.35 - 1.55 * i, SCREW[key][j]
            if abs(v) >= 0.05:
                c.path([(x, y - 0.33), (x + per * v, y - 0.33), (x + per * v, y + 0.33), (x, y + 0.33)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.45))
            side = 1 if v < 0 else -1
            words(c, x + 0.14 * side, y, signed(v), pos="right" if side > 0 else "left", gap=0, colour=colour)
        c.segment((x, 0.95), (x, 7.2), width=0.9, layer=MARK)
    for i, (_, t) in enumerate(ROWS):
        words(c, 0.2, 6.35 - 1.55 * i + 0.2 * (len(t) - 1), t[0], pos="right", gap=0)
        if len(t) > 1:
            words(c, 0.2, 6.35 - 1.55 * i - 0.2, t[1], pos="right", gap=0)
        if i:
            c.segment((0.2, 7.12 - 1.55 * i), (13.2, 7.12 - 1.55 * i), color="light", width=0.8)
    words(c, 8.15, 0.45, "change in percent: to the left less, to the right more", colour="mutedtext")
