"""O3, Chapter 1: problem slow and fast."""

from _o3_01 import axes, measured, page, words

from chb.figlib import FULL, figure


@figure("o3-01-problem-slow-and-fast", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="The rate against the concentration of B. Five points: 1.11 at 0.1, 2.00 at 0.2, 3.33 at 0.4, 5.00 at 0.8 and 6.67 at "
            "1.6 mol/L. The points rise less and less.")
def problem_slow_and_fast(c):
    page(c, FULL, 2.35)
    at = axes(c, (3.2, 11.2, 1.15, 5.2), (0, 1.8), (0, 8), [0, 0.4, 0.8, 1.2, 1.6], [0, 2, 4, 6, 8], "concentration of B in mol/L", "rate")
    for v in (2, 4, 6, 8):
        c.segment(at(0, v), at(1.8, v), color="muted", width=0.35)
    for b, r in ((0.1, 1.11), (0.2, 2.00), (0.4, 3.33), (0.8, 5.00), (1.6, 6.67)):
        measured(c, *at(b, r))
        words(c, at(b, r)[0] + 0.15, at(b, r)[1] - 0.22, f"{r:.2f}", "mutedtext", pos="right")
