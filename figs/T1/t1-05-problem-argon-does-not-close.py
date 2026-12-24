"""T1, Chapter 5, Problems. A page from a notebook. The nitrogen agrees; the argon is left to the reader."""

from _t1 import page, words

from chb.figlib import FULL, figure

W, H = 0.85 * FULL, 3.1
PURGE, SHARE = 5, 0.10
lost = PURGE * (1 - SHARE)
used = 99 - lost
made = used / 2
assert (lost, used, made, round(100 * used / 99, 1)) == (4.5, 94.5, 47.25, 95.5)
assert 2 * 24.75 == 49.5 == made + 2 * lost / 4
LINES = [("feed", "100 mol: 24.75 N₂, 74.25 H₂, 1.00 Ar"), ("purge", "5.00 mol, and 10 percent of it is Ar"), ("reactants in the purge", "5.00 × 0.90 = 4.50 mol"),
         ("used up", "99.00 − 4.50 = 94.50 mol"), ("NH₃", "94.50 / 2 = 47.25 mol"), ("used by the plant", "94.50 / 99.00 = 95.5 percent")]


@figure("t1-05-problem-argon-does-not-close", size=(W, H), kind="drawing",
        alt="A notebook page. Feed: 100 mol, with 24.75 of nitrogen, 74.25 of hydrogen and 1.00 of argon. Purge: 5.00 mol, 10 percent of it argon. Reactants in the purge: 5.00 times 0.90 is 4.50 mol. Used up: 99.00 minus 4.50 is 94.50 mol. Ammonia: 47.25 mol. Used by the plant: 95.5 percent. Check with nitrogen atoms: in 49.50, out 47.25 and 2.25, agrees.")
def way(c):
    w = W * 2.54
    page(c, W, H)
    c.path([(0.2, 0.2), (w - 0.2, 0.2), (w - 0.2, 7.65), (0.2, 7.65)], closed=True, width=1.1)
    for k in range(9):
        c.segment((0.2, 6.55 - 0.72 * k), (w - 0.2, 6.55 - 0.72 * k), color="light", width=0.6, layer=0)
    c.segment((0.95, 0.2), (0.95, 7.65), color="#D9480F", width=0.6, layer=0)
    words(c, 1.2, 7.05, "The loop with a small purge", pos="right", gap=0)
    for k, (a, b) in enumerate(LINES):
        words(c, 1.2, 6.19 - 0.72 * k, a, pos="right", gap=0, colour="mutedtext")
        words(c, 5.2, 6.19 - 0.72 * k, b, pos="right", gap=0)
    y = 6.19 - 0.72 * 6
    words(c, 1.2, y, "check, atoms of N", pos="right", gap=0, colour="mutedtext")
    words(c, 5.2, y, "in: 2 × 24.75 = 49.50 mol", pos="right", gap=0)
    words(c, 5.2, y - 0.72, "out: 47.25 + 2 × 1.125 = 49.50 mol", pos="right", gap=0)
    words(c, 1.2, y - 0.72, "it agrees", pos="right", gap=0)
