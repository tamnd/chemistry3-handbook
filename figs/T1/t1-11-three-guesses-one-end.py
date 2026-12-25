"""T1, Chapter 11, Section 2. The whole recycle from three first guesses: nothing, 900 mol and 380 mol."""

from _t1 import page, words
from _t1_05 import plot
from _t1_11 import NH3, REACT, ROUND, rounds

from chb.figlib import FULL, figure

H = 3.1
START = {"900 mol": ((800, 100), ROUND), "380 mol": ((340, 40), NH3), "0 mol": ((0, 0), REACT)}
WAY = {k: [sum(v) for v in rounds(100, s)] for k, (s, _) in START.items()}
assert [round(WAY[k][5]) for k in ("0 mol", "900 mol", "380 mol")] == [254, 573, 388]


@figure("t1-11-three-guesses-one-end", size=(FULL, H), kind="graph",
        alt="The recycle in mol over 100 rounds from three first guesses. From 900 mol the curve falls, from 0 mol it climbs, and from 380 mol it stays nearly level. After 5 rounds they are at 573, 254 and 388 mol. At the right end all three run together at 390 mol.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.2, 12.3, 6.55), (0, 100), (0, 1000), (0, 5, 20, 40, 60, 80, 100), (0, 200, 400, 600, 800, 1000), "round", "recycle, mol")
    c.segment(at(0, 390), at(100, 390), color="muted", width=1.0, dash="dashed")
    c.segment(at(5, 0), at(5, 700), color="muted", width=0.8, dash="dashed")
    for name, (_, colour) in START.items():
        c.path([at(k, v) for k, v in enumerate(WAY[name])], color=colour, width=2.0)
        c.circle(at(0, WAY[name][0]), 0.09, color=colour, fill=colour)
        c.circle(at(5, WAY[name][5]), 0.08, color=colour, fill="white", width=1.2)
    words(c, *at(4, 900), "one starts with far too much", pos="right", gap=0, colour=ROUND)
    words(c, *at(12, 270), "one starts with nothing", pos="right", gap=0, colour=REACT)
    words(c, *at(8, 600), "573 after 5 rounds", pos="right", gap=0, colour="mutedtext")
    words(c, *at(28, 470), "one was nearly right", pos="right", gap=0, colour=NH3)
    words(c, *at(100, 390), "390", pos="right", gap=3)
