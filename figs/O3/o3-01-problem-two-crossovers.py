"""O3, Chapter 1: problem two crossovers."""

from _o3_01 import bars, page, two

from chb.figlib import FULL, figure


@figure("o3-01-problem-two-crossovers", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Bars with thin error lines of 2 percent for the products in two flasks. Flask P: 48 percent dark, 4 mixed, 48 light. "
            "Flask Q: 25.5 percent dark, 49 mixed, 25.5 light.")
def problem_two_crossovers(c):
    page(c, FULL, 2.0)
    for (x0, y0, w, h), v in zip(two(c, 0.12, 0.2, 13.35, 4.05, ("flask P", "flask Q"), 0.35), ((48, 4, 48), (25.5, 49, 25.5)), strict=True):
        bars(c, x0 + 1.45, y0 + 0.72, 4.8, v, ("dark", "mixed", "light"), wide=0.9, step=1.35, error=2)
