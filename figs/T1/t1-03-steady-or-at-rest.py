"""T1, Chapter 3, Section 2. Four sinks: two with a level that stays, one that fills, one that empties."""

from _t1 import BACK, FILL, WATER, page, tint, words
from _t1_02 import stream, tap

from chb.figlib import FULL, figure

H = 2.3


@figure("t1-03-steady-or-at-rest", size=(FULL, H), kind="drawing",
        alt="Four sinks, cut open. In 1 the tap runs and the drain is open, and the level stays. In 2 the tap is closed and a plug sits in the drain, and the level stays. In 3 the tap runs and the plug sits in the drain, and an arrow shows that the level rises. In 4 the tap is closed and the drain is open, and an arrow shows that the level falls.")
def way(c):
    page(c, FULL, H)
    for k, (runs, opened, text) in enumerate(((True, True, "the level stays"), (False, False, "the level stays"), (True, False, "it rises"), (False, True, "it falls"))):
        x = 0.25 + 3.35 * k
        y, top, level = 1.65, 3.55, 2.75
        c.path([(x, top), (x + 0.25, y), (x + 1.3, y), (x + 1.3, y - 0.45)], width=1.8)
        c.path([(x + 1.6, y - 0.45), (x + 1.6, y), (x + 2.6, y), (x + 2.85, top)], width=1.8)
        c.path([(x + 0.12, level), (x + 0.25, y + 0.03), (x + 2.6, y + 0.03), (x + 2.73, level)], closed=True, color=None, fill=tint(WATER, 0.7), layer=BACK)
        c.segment((x + 0.12, level), (x + 2.73, level), color=WATER, width=1.3)
        tap(c, x + 1.15, 4.15, 0.8, wall=1.9)
        if runs:
            stream(c, x + 1.15, level, 4.15, 0.09)
        if opened:
            c.path([(x + 1.32, y + 0.02), (x + 1.58, y + 0.02), (x + 1.55, y - 0.85), (x + 1.35, y - 0.85)], closed=True, color=WATER, width=0.6, fill=tint(WATER, 0.6), layer=FILL)
        else:
            c.path([(x + 1.2, y + 0.16), (x + 1.7, y + 0.16), (x + 1.58, y - 0.16), (x + 1.32, y - 0.16)], closed=True, width=1.0, fill="#1b1b1b")
        if k == 2:
            c.arrow((x + 2.15, 2.3), (x + 2.15, 3.35), width=1.8)
        if k == 3:
            c.arrow((x + 2.15, 3.2), (x + 2.15, 2.15), width=1.8)
        words(c, x + 1.45, 0.3, f"{k + 1}: {text}")
