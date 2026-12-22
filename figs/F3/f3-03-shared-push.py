"""F3, Chapter 3, fig:sca-shared-push. Ten readings, and the same ten with one push for all."""

from _f3_03 import MEAN, READ, SPREAD, deviation, mean

from chb.figlib import WIDE, figure

ERRORS = [-1.55, -0.95, -0.7, -0.25, -0.1, 0.2, 0.45, 0.6, 0.9, 1.4]      # made up, with the sum zero
PUSH = 3.0
assert abs(sum(ERRORS)) < 1e-9 and abs(mean([e + PUSH for e in ERRORS]) - PUSH) < 1e-9
assert abs(deviation([e + PUSH for e in ERRORS]) - deviation(ERRORS)) < 1e-9


@figure("f3-03-shared-push", size=(WIDE, 2.1), kind="drawing",
        alt="Two rows of ten dots on a line. In the upper row the mean of the dots, a triangle, stands on the dashed line of "
            "the true value. In the lower row all dots and the triangle stand to the right by the same distance, and an "
            "arrow b marks it. The bar for the standard deviation is as long in both rows.")
def shared_push(c):
    s = deviation(ERRORS)
    c.path([(0, 3.0), (0, -0.75)], color="muted", width=0.9, dash="dashed")
    c.text((0, 3.05), "true value", pos="above", gap=2)
    for y, push in ((2.0, 0.0), (0.0, PUSH)):
        c.segment((-2.3, y), (5.2, y), color="muted", width=0.6)
        for e in ERRORS:
            c.point((e + push, y), color=READ, r=2.5)
        c.polygon([(push, y - 0.12), (push - 0.14, y - 0.42), (push + 0.14, y - 0.42)], fill=MEAN, color=MEAN, width=0.3)
        c.segment((push, y + 0.38), (push + s, y + 0.38), color=SPREAD, width=2.0)
        c.label((push + s + 0.08, y + 0.38), "s", pos="right", gap=1, color=SPREAD)
    c.arrow((0, 0.38), (PUSH, 0.38), color="ink", width=1.0)
    c.label((PUSH / 2, 0.38), "b", pos="above", gap=2)
    c.text((-2.5, 2.0), "no push", pos="left", gap=0)
    c.text((-2.5, 0.0), "one push for all", pos="left", gap=0)
