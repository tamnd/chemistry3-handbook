"""Q2, Chapter 3, fig:bas-two-rungs. A line through two rungs of the ladder and its end. Data: data/Q2/set-trials, rungs.csv."""
from _q2_03 import FULL, INK, STRUT, WAVE, computed, figure, num, page
from _q2_03_rungs import plot, rungs


@figure("q2-03-two-rungs-one-limit", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The part of the energy that MP2 adds, against one over X to the third power, for the four rungs D, T, Q and 5. A line through T and Q goes on to the left edge, where X has no end, and an open circle marks the estimate there.")
def limit(c):
    page(c, FULL, 3.0)
    data = rungs()
    f = plot(c, data, 7.2)
    end = (64 * data[4] - 27 * data[3]) / 37
    slope = (data[3] - end) * 27
    c.segment(f(0, end), f(1 / 27, end + slope / 27), color=WAVE, width=1.2)
    computed(c, f(0, end), INK, r=3.0)
    c.text(f(0, end), STRUT + "from T and Q: " + num(end, 4), pos="below right", gap=5)
