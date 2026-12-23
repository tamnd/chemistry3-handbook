"""P3, Chapter 13, fig:sqz-errors-before-and-after. The mean misses at the four pressures, before and after."""

from _p3_13 import GOLD, GREY, PLUM, SHIFT, dot, misses, page, ph, points, words

from chb.figlib import FULL, figure

COLOURS = "real"
PS = (10, 30, 50, 100)


def means(shift, real):
    row = misses(shift, real)
    return [sum(m for (t, q, y), m in zip(points(), row) if q == p) / sum(1 for t, q, y in points() if q == p) for p in PS]


REAL, IDEAL = [(means(0, r), means(SHIFT, r)) for r in (True, False)]
assert [round(v, 1) for v in REAL[0] + IDEAL[0]] == [6.1, 5.3, 5.0, 3.1, 5.5, 3.8, 2.6, -1.2]
assert max(map(abs, REAL[1])) < 1.05 and round(IDEAL[1][-1], 1) == -5.1


@figure("p3-13-errors-before-and-after", size=(FULL, 3.0), kind="graph",
        alt="Two panels with the mean miss at 10, 30, 50 and 100 atmospheres. Real gases: before the shift 6.1, 5.3, 5.0 and "
            "3.1 percent, after it within one percent of zero. Ideal gases: before the shift 5.5, 3.8, 2.6 and minus 1.2, "
            "after it from minus 0.3 down to minus 5.1.")
def errors_before_and_after(c):
    page(c, FULL, 3.0)
    for x0, title, (before, after), colour in ((1.5, "real gases", REAL, PLUM), (8.2, "ideal gases", IDEAL, GOLD)):
        f = ph.Frame(c, (0, 110), (-6, 8), box=(x0, 1.05, x0 + 4.0, 6.3))
        f.axes("p", "\\text{miss}", "atm", "percent", xticks=(0, 50, 100), yticks=(-6, -4, -2, 0, 2, 4, 6, 8), yticklabels=("−6", "−4", "−2", "0", "2", "4", "6", "8"))
        c.segment(f(0, 0), f(110, 0), width=1.1)
        for row, ink, how in ((before, GREY, "before"), (after, colour, "after")):
            c.path([f(p, v) for p, v in zip(PS, row)], color=ink, width=1.3)
            for p, v in zip(PS, row):
                dot(c, f(p, v), ink, r=0.1, open_=how == "before")
        words(c, f(58, before[2]), "before", pos="above right", color=GREY, gap=2)
        words(c, f(40, after[1] - 0.2) if colour == PLUM else f(58, after[2]), "after", pos="below" if colour == PLUM else "above right", color=colour, gap=6)
        words(c, f(109, 7.2), title, pos="left", color=colour, gap=0)
