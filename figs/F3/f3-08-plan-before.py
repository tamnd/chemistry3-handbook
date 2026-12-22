"""F3, Chapter 8, fig:two-plan-before. A page of a notebook with the plan of ex:two-plan."""

from _f3_08 import GAP, MADE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GAP_MGL, S_DIFF = 0.2, 0.15
assert 4 < 8 * (S_DIFF / GAP_MGL) ** 2 < 5
LINES = [
    ("Question", "do the two methods for iron differ?"),
    ("Gap that matters", "0.2 mg/L"),
    ("Scatter", "0.15 mg/L for a difference, from the first trial"),
    ("Plan", "7 pairs: seven samples, each split in two"),
    ("Order", "a coin for each pair says which method goes first"),
    ("Test", "mean difference against zero, 6 degrees of freedom"),
    ("Odd reading", "stays in, and we give the result with and without it"),
    ("Looks at the data", "one, after the last pair"),
]


@figure("f3-08-plan-before", size=(WIDE, 2.75), aspect="auto", kind="drawing",
        alt="A ruled page with a date of 4 May, before the first sample, and eight lines: question, gap that matters, scatter, "
            "plan, order, test, odd reading and the number of looks at the data.")
def plan_before(c):
    f = ph.Frame(c, (0, 10), (0, 10))
    c.path([f(0.05, 0.05), f(9.95, 0.05), f(9.95, 9.95), f(0.05, 9.95)], closed=True, width=1.0, fill="white")
    c.path([f(2.75, 0.05), f(2.75, 9.95)], color=MADE, width=0.6)
    c.text(f(9.7, 9.35), "4 May, before the first sample", pos="left", gap=0, color=MADE)
    for k, (name, words) in enumerate(LINES):
        y = 8.35 - 1.08 * k
        c.segment(f(0.05, y - 0.42), f(9.95, y - 0.42), color="muted", width=0.3)
        c.text(f(2.6, y), name, pos="left", gap=0, color=GAP, size="footnotesize")
        c.text(f(2.95, y), words, pos="right", gap=0, size="footnotesize")
