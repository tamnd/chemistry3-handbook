"""T1, Chapter 11, Section 5. The ammonia loop with its numbers: what can be turned, and what one wants to know."""

from _t1 import ENERGY, GONE, MASS, ROUND, arrow, page, words
from _t1_05 import S, loop
from _t1_11 import ARGON, NH3, RED

from chb.figlib import FULL, figure

H = 3.35
SUM = {k: sum(v.values()) for k, v in S.items()}
assert [round(SUM[k]) for k in (1, 2, 3, 4, 5, 6, 7)] == [100, 490, 445, 45, 400, 10, 390]
Q = 22.5 * 91.8
assert round(Q) == 2066


@figure("t1-11-plant-with-numbers", size=(FULL, H), kind="drawing",
        alt="The ammonia loop with the total of each stream in mol: 100 fresh gas with 1 percent of argon, 490 into the reactor, 445 behind it, 45 mol of ammonia, 400 before the split, 10 in the purge, 390 in the recycle. A wavy arrow takes 2066 kJ of heat out of the reactor. In the reactor a fifth reacts, and at the split 1 part of 40 leaves.")
def way(c):
    page(c, FULL, H)
    y = 4.25
    loop(c, y, up=2.3, down=1.7, numbers=(), x={"in": 0.3, "out": 13.2})
    arrow(c, [(5.4, y - 0.55), (5.4, y - 2.25)], "energy")
    for x, z, v, t, colour in ((1.5, y, 1, "fresh gas", MASS), (3.75, y, 2, "", MASS), (6.9, y, 3, "", MASS), (10.0, y, 5, "", MASS), (12.2, y, 6, "purge", GONE), (6.95, y + 2.3, 7, "", ROUND)):
        words(c, x, z + 0.35, f"{SUM[v]:.0f}", colour=colour)
        if t:
            words(c, x, z - 0.38, t, colour=colour)
    words(c, 6.95, y + 1.95, "recycle", colour=ROUND)
    words(c, 1.5, y - 0.8, "1 percent argon", colour=ARGON)
    words(c, 8.6, y - 2.0, ["45 mol of ammonia"], pos="right", gap=0, colour=NH3)
    words(c, 5.2, y - 2.0, ["2066 kJ of heat"], pos="left", gap=0, colour=ENERGY)
    words(c, 5.4, y + 0.9, "a fifth reacts", colour=RED)
    words(c, 11.35, y + 1.1, ["1 part of 40", "leaves"], pos="right", gap=0, colour=RED)
    words(c, 6.75, 0.6, "all streams in mol, for 100 mol of fresh gas", colour="mutedtext")
