"""P1, Chapter 14, fig:sti-lab-drop-counts. Simulated readings of the home lab: the count against the mass."""

from _p1_14 import COLD, HOT
from _p1_14_lab import MASS, MEAN, RUNS, TWENTY

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-14-lab-drop-counts", size=(FULL, 2.5), panels=2, aspect="auto", kind="graph",
        alt="Two graphs of the same ten simulated runs. Left, the number of drops: liquid A has 21 to 26, mean 23, and liquid B "
            "30 to 39, mean 34. Right, the mass on the coin: A has a mean of 1.19 grams and B of 0.70 grams.")
def lab_drop_counts(a, b):
    assert MEAN["B"] > MEAN["A"] and MASS["A"] > MASS["B"]
    for c, unit, name, high, ticks, scale, words in (
            (a, "", "drops", 45, (0, 10, 20, 30, 40), dict.fromkeys("AB", 1.0), "the count (simulated)"),
            (b, "g", "mass", 1.6, (0, 0.5, 1.0, 1.5), {k: v / 20 for k, v in TWENTY.items()}, "the mass (simulated)")):
        f = ph.Frame(c, (0, 3), (0, high))
        f.axes("", rf"\mathrm{{{name}}}", "", unit, xticks=(), yticks=ticks, grid=False)
        for x, k, colour in ((0.9, "A", COLD), (2.1, "B", HOT)):
            for i, n in enumerate(RUNS[k]):
                f.point(x + 0.09 * (i - 2), n * scale[k], color=colour, hollow=k == "B")
            mean = MEAN[k] * scale[k]
            c.segment(f(x - 0.36, mean), f(x + 0.36, mean), color=colour, width=1.8)
            c.text(f(x, 0.09 * high), f"liquid {k}", pos="center", color=colour)
        c.caption = words
