"""F3, Chapter 7, fig:rep-two-readings. The four cases of two readings around the true value."""

from _f3_07 import GOOD, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CASES = [("both above", 0.7, 1.7, False), ("both below", -1.4, -0.5, False), ("one below, one above", -0.6, 1.2, True),
         ("one above, one below", 0.5, -1.5, True)]
assert all((a * b < 0) == between for _, a, b, between in CASES)


@figure("f3-07-two-readings", size=(WIDE, 2.3), aspect="auto", kind="drawing",
        alt="Four columns with a horizontal line through all of them, the true value. In the first column both readings lie above the line, "
            "in the second both below, in the last two one lies on each side. A bar joins the two readings of a column, and it "
            "crosses the line in the last two columns only.")
def two_readings(c):
    f = ph.Frame(c, (0, 4), (-2.0, 2.4))
    c.path([f(0, 0), f(4, 0)], color="ink", width=0.9)
    c.text(f(0, 0.0), "true value", pos="above right", gap=2, size="footnotesize")
    for i, (words, a, b, between) in enumerate(CASES):
        x = i + 0.5 + (0.12 if i == 0 else 0)
        c.segment(tuple(f(x, a)), tuple(f(x, b)), color=GOOD if between else MEAN, width=2.0)
        for k, v in ((1, a), (2, b)):
            c.point(f(x, v), color=READ, r=3.0)
            c.text(f(x, v), str(k), pos="right", gap=5, size="footnotesize", color=READ)
        first, _, last = words.partition(", ")
        c.text(f(i + 0.5, -2.35), first + ("," if last else ""), pos="center", gap=0, size="footnotesize")
        if last:
            c.text(f(i + 0.5, -2.75), last, pos="center", gap=0, size="footnotesize")
    c.text(f(1.0, 2.4), "outside", pos="center", gap=0, color=MEAN)
    c.text(f(3.0, 2.4), "between them", pos="center", gap=0, color=GOOD)
