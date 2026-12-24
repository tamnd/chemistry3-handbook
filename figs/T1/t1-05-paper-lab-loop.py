"""T1, Chapter 5, the activity. Three empty tables, and the way of the last row into the next one."""

from _t1 import ROUND, arrow, page, tint, words

from chb.figlib import FULL, figure

H = 3.35
ROWS = ["comes back", "fresh gas", "before the reactor", "reacts, or is made", "behind the reactor", "leaves", "goes round"]


@figure("t1-05-paper-lab-loop", size=(FULL, H), kind="drawing",
        alt="Three empty tables for rounds 1, 2 and 3, each with columns for nitrogen, hydrogen, argon and ammonia. The rows are: comes back, fresh gas, before the reactor, reacts or is made, behind the reactor, leaves, goes round. All cells are empty. An arrow leads from the row goes round to the row comes back of the next table.")
def way(c):
    page(c, FULL, H)
    left, w, h, top = 3.25, 3.0, 0.77, 6.75
    for j, name in enumerate(ROWS):
        words(c, left - 0.12, top - h * (j + 0.5), name, pos="left", gap=0)
    for k in range(3):
        x0 = left + k * (w + 0.45)
        words(c, x0 + w / 2, top + 1.05, f"round {k + 1}", colour="ink")
        for i, s in enumerate(("N₂", "H₂", "Ar", "NH₃")):
            words(c, x0 + w * (i + 0.5) / 4, top + 0.35, s)
        c.path([(x0, top - 7 * h), (x0 + w, top - 7 * h), (x0 + w, top), (x0, top)], closed=True, width=1.1)
        for j in (0, 6):
            c.path([(x0, top - h * (j + 1)), (x0 + w, top - h * (j + 1)), (x0 + w, top - h * j), (x0, top - h * j)], closed=True, color=None, fill=tint(ROUND, 0.85), layer=0)
        for j in range(1, 7):
            c.segment((x0, top - h * j), (x0 + w, top - h * j), color="light", width=0.8, layer=1)
        for i in range(1, 4):
            c.segment((x0 + w * i / 4, top - 7 * h), (x0 + w * i / 4, top), color="light", width=0.8, layer=1)
        if k < 2:
            g = x0 + w + 0.22
            arrow(c, [(x0 + w, top - 6.5 * h), (g, top - 6.5 * h), (g, top - 0.5 * h), (x0 + w + 0.45, top - 0.5 * h)], colour=ROUND, width=1.3)
    words(c, 6.73, 0.45, "all numbers in mol; the last row is the first row of the next round", colour="mutedtext")
