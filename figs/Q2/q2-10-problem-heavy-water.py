"""Q2, Chapter 10, fig:irn-heavy. The waves of water with none, one and two heavy hydrogen atoms."""

from _q2_10 import FULL, GREY, HYBRID, Strip, computed, lines, measured, page, rows, words

from chb.figlib import figure


BANDS = {"H$_2$O": (1595, 3657, 3756), "HDO": (1402, 2727, 3707), "D$_2$O": (1178, 2671, 2788)}


@figure("q2-10-problem-heavy-water", size=(FULL, 2.6), kind="spectrum",
        alt="Three rows from 4000 to 1000 wavenumbers, for water, for water with one heavy hydrogen atom, and for heavy water. Rings show the computed waves after "
            "the factor, dots the measured bands. With heavy hydrogen the high pair near 3700 goes down to near 2700, and the low one from 1595 to 1178.")
def fig(c):
    page(c, FULL, 2.6)
    heavy = {n: [float(r["wave_per_cm"]) for r in rows("Q2/spectra-5/extract/heavy.csv") if r["structure"] == n] for n in ("water-one-heavy", "water-both-heavy")}
    s = Strip(c, 1.6, 13.2, 1.3, 4.4, left=4000, right=1000)
    s.axis(ticks=(4000, 3500, 3000, 2500, 2000, 1500, 1000))
    for i, (name, w) in enumerate(zip(BANDS, ([v for v, _ in lines("water")], heavy["water-one-heavy"], heavy["water-both-heavy"]))):
        y = 5.0 - 1.45 * i
        words(c, 0.8, y, name)
        c.segment((1.6, y), (13.2, y), color=GREY, width=0.4)
        computed(c, [(s.x(0.960 * v), y + 0.22) for v in w], color=HYBRID)
        measured(c, [(s.x(v), y - 0.22) for v in BANDS[name]])
    words(c, 7.3, 6.1, "computed, times 0.960", color=HYBRID, pos="right")
    words(c, 11.2, 6.1, "measured", pos="right")
