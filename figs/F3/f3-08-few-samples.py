"""F3, Chapter 8, fig:two-few-samples. The number of comparisons in the five examples of Student's paper (Section IX)."""

from _f3_08 import OTHER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# From the paper: hours of sleep of ten patients; hard and soft seed in six pots; two manures in two fields of two years; seed
# dried in a kiln in eleven plots; large and small seed in two years.
EXAMPLES = (("seed dried in a kiln", 11), ("a sleeping drug", 10), ("hard and soft wheat", 6), ("two manures", 4), ("large and small seed", 2))


@figure("f3-08-few-samples", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="Five rows of dots. Seed dried in a kiln has eleven, a sleeping drug ten, hard and soft wheat six, two manures four, "
            "and large and small seed two.")
def few_samples(c):
    f = ph.Frame(c, (-5.6, 12.4), (0, 5))
    for k, (words, n) in enumerate(EXAMPLES):
        y = 4.5 - k
        c.text(f(0.2, y), words, pos="left", gap=0)
        for j in range(n):
            c.point(f(j + 1, y), color=OTHER, r=3.0)
        c.text(f(n + 1, y), str(n), pos="center", color="muted")
