"""F3, Chapter 8, fig:two-problem-crowds. Four pairs of groups; two of them have the same t (made-up numbers)."""

from _f3_08 import AIR, MADE, gap_of, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ONE, TWO = (-1.2, -0.5, 0.1, 0.4, 1.2), (-1.1, -0.6, 0.0, 0.6, 1.1)
assert abs(sum(ONE)) < 1e-9 and abs(sum(TWO)) < 1e-9
PAIRS = [([m + s * z for z in ONE], [m + g + s * z for z in TWO]) for m, g, s in ((32, 18, 12), (44, 12, 2.6), (47, 6, 4), (49, 1, 3.4))]
assert [f"{gap_of(a, b)[2]:.1f}" for a, b in PAIRS] == ["2.6", "8.1", "2.6", "0.5"]


@figure("f3-08-problem-crowds", size=(FULL, 2.4), panels=4, cols=2, aspect="auto", kind="graph",
        alt="Four pictures with the same axis from 10 to 70. In a, two wide groups with means at 32 and 50. In b, two tight groups at "
            "44 and 56 that do not touch. In c, two groups at 47 and 53 that overlap a little. In d, two groups at 49 and 50 that "
            "cover each other.")
def problem_crowds(cs):
    for c, (a, b) in zip(cs, PAIRS, strict=True):
        f = ph.Frame(c, (8, 72), (-0.9, 3.0))
        c.path([f(10, 0), f(70, 0)], width=0.8)
        for v in range(10, 71, 10):
            c.tick(f(v, 0))
            c.text(f(v, 0), str(v), pos="below", gap=3)
        for g, colour, y in ((a, MADE, 0.8), (b, AIR, 1.9)):
            for v in g:
                c.point(f(v, y), color=colour, r=2.0)
            c.path([f(mean(g), y - 0.4), f(mean(g), y + 0.4)], color=colour, width=1.5)
