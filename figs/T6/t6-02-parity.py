"""T6, Chapter 2, fig:rfd-parity. 91 rates from chords of 12 seconds of all 18 runs against the law 33 S/(31 + S). Each run has one mark, and three runs are picked out."""

from _t6 import GREY, TANK, WRONG, dot, page, plot, says, words
from _t6_02 import chords, eats, enzyme

from chb.figlib import FULL, figure


@figure("t6-02-parity", size=(FULL, 3.6), kind="graph",
        alt="Measured rate against computed rate, both from 0 to 26 micromol per litre and minute. The 91 dots lie along the "
            "diagonal and nearly all between two dashed lines at 10 percent. The dots of one picked run lie all above the diagonal, "
            "those of another all below.")
def views(c):
    page(c, FULL, 3.6)
    R = enzyme()
    got = {r: [(eats(s), v) for s, v in chords(rows)] for r, rows in R.items()}
    n = sum(len(v) for v in got.values())
    assert (len(got), n) == (18, 91)
    mean = {r: sum(v / u - 1 for u, v in p) / len(p) for r, p in got.items()}
    low, high = min(mean, key=mean.get), max(mean, key=mean.get)
    at = plot(c, (3.2, 1.5, 9.0, 7.3), (0, 27), (0, 27), (0, 5, 10, 15, 20, 25), (0, 5, 10, 15, 20, 25), "computed, µmol/(L min)", "measured, µmol/(L min)")
    c.segment(at(0, 0), at(27, 27), color="ink", width=1.0)
    for f in (0.9, 1.1):
        c.segment(at(0, 0), at(27 / max(f, 1), 27 * min(f, 1)), color=GREY, width=0.9, dash="dashed")
    for r, p in got.items():
        for u, v in p:
            assert max(u, v) < 27
            if r not in (low, high):
                c.circle(at(u, v), 0.06, fill=GREY, color=GREY, width=0.4)
    for r, ink in ((low, TANK), (high, WRONG)):
        for u, v in got[r]:
            dot(c, *at(u, v), colour=ink, r=0.08)
    words(c, 9.6, 6.2, f"run {high}: all above", pos="right", colour=WRONG)
    words(c, 9.6, 5.6, f"run {low}: all below", pos="right", colour=TANK)
    words(c, 9.6, 4.6, ["dashed: 10 percent", "away"], pos="right", colour="mutedtext")
    assert all(v > u for u, v in got[high]) and all(v < u for u, v in got[low])
    says(c, 13.2, 0.35, "measured, 91 steps of 12 s")
