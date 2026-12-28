"""Q2, Chapter 3, fig:bas-lies. A line through the first two rungs only. Data: data/Q2/set-trials, rungs.csv."""
from _q2_03 import BAD, FULL, WAVE, computed, figure, page
from _q2_03_rungs import plot, rungs


@figure("q2-03-limit-that-lies", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The part of the energy that MP2 adds, against one over X to the third power, for four rungs. A red line goes through the two rungs at the right, D and T, and meets the left edge at another height than the line through the two best rungs.")
def lies(c):
    page(c, FULL, 2.9)
    data = rungs()
    f = plot(c, data, 7.1)
    for pair, colour, dash in (((2, 3), BAD, "solid"), ((4, 5), WAVE, "dashed")):
        end = (pair[1] ** 3 * data[pair[1]] - pair[0] ** 3 * data[pair[0]]) / (pair[1] ** 3 - pair[0] ** 3)
        slope = (data[pair[0]] - end) * pair[0] ** 3
        c.segment(f(0, end), f(1 / 8, end + slope / 8), color=colour, width=1.2, dash=dash)
        computed(c, f(0, end), colour, r=2.8)
