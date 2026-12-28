"""B3, Chapter 14, fig:cpr-problem-hundred. One hundred changed texts after a cut, sorted by letters added or lost; invented."""

from _b3 import DNA, EDGE, page
from _b3_01 import words
from chb.figlib import FULL, figure

COUNT = {2: 3, 1: 24, -1: 12, -2: 10, -3: 9, -4: 7, -5: 5, -6: 6, -7: 9, -8: 4, -9: 5, -10: 6}


@figure("b3-14-problem-hundred-repairs", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Twelve bars. Two letters added 3, one added 24. Lost letters: one 12, two 10, three 9, four 7, five 5, six 6, seven 9, eight 4, nine 5, ten 6.")
def hundred(c):
    assert sum(COUNT.values()) == 100
    page(c, FULL, 2.2)
    x0, step, foot, unit = 0.9, 1.0, 1.25, 0.155
    for k, (d, n) in enumerate(COUNT.items()):
        x = x0 + (k + 0.5) * step
        c.polygon([(x - 0.33, foot), (x + 0.33, foot), (x + 0.33, foot + n * unit), (x - 0.33, foot + n * unit)], fill=DNA, color=None)
        words(c, x, foot + n * unit + 0.03, f"{n}", "above", gap=1)
        words(c, x, foot - 0.08, f"+{d}" if d > 0 else f"−{-d}", "below", gap=1)
    c.segment((x0, foot), (x0 + 12 * step, foot), color=EDGE, width=1.0)
    words(c, x0 + 6 * step, 0.35, "letters more or fewer than before the cut")
    words(c, x0 + 12 * step, 5.1, "texts out of 100 changed ones", "left")
