"""Q2, Chapter 10, fig:irn-both-fit. The two lines of propane, measured and computed with the spread."""

from _q2_10 import FULL, HYBRID, SMALL, carbon, computed, page, rect, shift_line, spread, words

from chb.figlib import figure


@figure("q2-10-when-both-fit", size=(FULL, 2.2), kind="graph",
        alt="A scale of shifts. Two measured marks at 16.63 and 16.37 stand almost at the same place. Two computed marks, for the CH3 and the CH2 carbon atoms, "
            "have bars for the spread that are many times wider than the gap of the two lines and cover each other.")
def fig(c):
    page(c, FULL, 2.2)
    a, b = shift_line("propane")
    s = spread()
    v = {k: a - b * x for k, x in carbon("propane").items()}
    lo = 2 * int(min([16.37, *v.values()]) / 2 - s / 2 - 1)
    hi = 2 * int(max([16.63, *v.values()]) / 2 + s / 2 + 2)

    def x(t):
        return 2.6 + 10.2 * (hi - t) / (hi - lo)
    c.segment((2.6, 1.3), (12.8, 1.3), width=0.9)
    for t in range(lo, hi + 1, 2):
        c.segment((x(t), 1.3), (x(t), 1.2), width=0.8)
        words(c, x(t), 0.95, str(t).replace("-", "$-$"), size=SMALL)
    words(c, 7.7, 0.4, "carbon shift / ppm")
    for y, k, name in ((3.9, "CH3", "CH$_3$"), (2.9, "CH2", "CH$_2$")):
        words(c, 2.4, y, name, pos="left", color=HYBRID)
        rect(c, x(v[k] + s), y - 0.16, x(v[k] - s), y + 0.16, color=HYBRID, fill=HYBRID, k=0.82)
        computed(c, [(x(v[k]), y)], color=HYBRID)
    for d in (16.63, 16.37):
        c.segment((x(d), 1.3), (x(d), 4.6), width=1.2)
    words(c, x(16.5), 4.95, "measured", size=SMALL)
