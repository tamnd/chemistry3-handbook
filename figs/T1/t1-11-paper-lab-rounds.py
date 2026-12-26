"""T1, Chapter 11, the paper lab. The empty table for six rounds, with a line for the jump and one for the test."""

from _t1 import page, tint, words
from _t1_11 import ARGON, NH3, REACT, RED

from chb.figlib import FULL, figure

H = 3.55
EDGE = (0.3, 2.3, 4.2, 6.1, 8.0, 9.9, 11.55, 13.2)


@figure("t1-11-paper-lab-rounds", size=(FULL, H), kind="drawing",
        alt="An empty table. Its columns are: round, then for the reactants comes back, mixed + 99 and left × 0.8, then for the argon comes back, mixed + 1 and the change. The rows are the start and the rounds 1 to 6. Below are two lines to fill in: jump, with reactants and argon, and test, with 99 is equal to used plus leaves, and 1 is equal to leaves.")
def way(c):
    page(c, FULL, H)
    top, h = 7.35, 0.62
    words(c, (EDGE[1] + EDGE[4]) / 2, 8.55, "reactants, mol", colour=REACT)
    words(c, (EDGE[4] + EDGE[7]) / 2, 8.55, "argon, mol", colour=ARGON)
    head = (("round",), ("comes", "back"), ("mixed", "+ 99"), ("left", "× 0.8"), ("comes", "back"), ("mixed", "+ 1"), ("change",))
    for k, t in enumerate(head):
        ink = REACT if k in (1, 2, 3) else ARGON if k > 3 else "mutedtext"
        words(c, (EDGE[k] + EDGE[k + 1]) / 2, 7.8, list(t), colour=ink)
    for r in range(7):
        y = top - h * r
        if r == 0:
            c.path([(EDGE[0], y - h), (EDGE[-1], y - h), (EDGE[-1], y), (EDGE[0], y)], closed=True, color=None, fill=tint(RED, 0.9), layer=0)
        words(c, (EDGE[0] + EDGE[1]) / 2, y - h / 2, "start" if r == 0 else str(r))
        c.segment((EDGE[0], y), (EDGE[-1], y), color="ink" if r == 0 else "light", width=0.9)
    low = top - 7 * h
    c.segment((EDGE[0], low), (EDGE[-1], low), width=0.9)
    for k, x in enumerate(EDGE):
        c.segment((x, low), (x, top), color="ink" if k in (0, 1, 4, 7) else "light", width=0.9)
    for y, name, colour, parts in ((2.15, "jump", NH3, (("reactants", 2.0, 4.2), ("argon", 6.9, 8.4))), (1.2, "test", RED, (("99  =", 2.0, 3.1), ("used  +", 5.0, 6.2), ("leaves;   1  =", 8.1, 10.2), ("leaves", 12.1, None)))):
        words(c, 0.3, y, name, pos="right", gap=0, colour=colour)
        for t, x, u in parts:
            words(c, x, y, t, pos="right", gap=0)
            if u:
                c.segment((u, y - 0.18), (u + 1.75, y - 0.18), color="muted", width=0.9)
    words(c, 6.75, 0.4, "of what is left, and of the mixed argon, 39 parts of 40 come back", colour="mutedtext")
