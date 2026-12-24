"""T1, Chapter 11, Section 2. The loop, cut open at the recycle: a guess at one end, and what the plant makes of it at the other."""

from _t1 import GONE, arrow, page, words
from _t1_05 import joint
from _t1_11 import ARGON, NH3, REACT, RED, ROUND, block, once, scissors

from chb.figlib import FULL, figure

H = 3.05
GUESS = (0.0, 0.0)
MIX = (99.0, 1.0)
LEFT = (0.8 * MIX[0], MIX[1])
BACK = once(GUESS)
assert round(LEFT[0], 1) == 79.2 and round(BACK[0], 1) == 77.2 and abs(0.975 * LEFT[0] - BACK[0]) < 1e-9


@figure("t1-11-cut-and-guess", size=(FULL, H), kind="drawing",
        alt="The ammonia loop with a cut in the recycle. At the left end of the cut stands the guess: 0 mol of reactants and 0 mol of argon. Then come mix with 99 and 1.00 mol, react, part with 9.9 mol of ammonia going down, 79.2 and 1.00 mol before the split. At the right end of the cut arrives what the plant makes: 77.2 mol of reactants and 0.98 mol of argon. A pair of scissors stands between the ends.")
def way(c):
    page(c, FULL, H)
    y, top, mix, a, b, split = 3.3, 6.1, 2.2, 5.0, 8.4, 11.2
    arrow(c, [(0.3, y), (mix - 0.17, y)])
    joint(c, mix, y)
    arrow(c, [(mix + 0.17, y), (a - 0.75, y)])
    block(c, a, y, "react", 1.5, 1.0)
    arrow(c, [(a + 0.75, y), (b - 0.75, y)])
    block(c, b, y, "part", 1.5, 1.0)
    arrow(c, [(b + 0.75, y), (split - 0.17, y)])
    joint(c, split, y)
    arrow(c, [(split + 0.17, y), (13.2, y)], "gone")
    arrow(c, [(b, y - 0.5), (b, y - 1.6)], colour=NH3)
    arrow(c, [(split, y + 0.17), (split, top), (8.2, top)], "round")
    arrow(c, [(5.3, top), (mix, top), (mix, y + 0.17)], "round")
    scissors(c, 6.75, top - 0.1, 90, 1.25)
    words(c, 3.7, top + 0.85, "your guess", colour=ROUND)
    words(c, 3.7, top + 0.4, ["0 mol and 0 mol"])
    words(c, 9.7, top + 0.85, "what the plant makes of it", colour=ROUND)
    words(c, 9.7, top + 0.4, f"{BACK[0]:.1f} mol and {BACK[1] + 1e-9:.2f} mol")
    words(c, 1.05, y + 0.95, "99 mol", colour=REACT)
    words(c, 1.05, y + 0.45, "1.00 mol", colour=ARGON)
    for x, (r, g) in ((3.3, MIX), (9.95, LEFT)):
        words(c, x, y + 0.75, f"{r:.4g}", colour=REACT)
        words(c, x, y + 0.35, f"{g:.2f}", colour=ARGON)
    words(c, mix, y - 0.5, "mix")
    words(c, split, y - 0.5, "split")
    words(c, b + 0.2, y - 1.35, "9.9 mol of ammonia", pos="right", gap=0, colour=NH3)
    words(c, 12.45, y + 0.4, "1 part of 40", colour=GONE)
    words(c, 0.4, 1.0, "blue: reactants", pos="right", gap=0, colour=REACT)
    words(c, 0.4, 0.55, "ochre: argon", pos="right", gap=0, colour=ARGON)
    words(c, 6.3, 0.55, "are the two ends the same? if not, go round again", pos="right", gap=0, colour=RED)
