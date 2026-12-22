"""F3, Chapter 1, fig:val-problem-letter-by-drops. A letter weighed with drops of water on a scale with steps of 1 g."""

from _f3_01 import LATER, MEAN, READ, math

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DROP, N = 0.048, 13
LETTER = 119.5 - 100.5 - N * DROP
assert f"{LETTER:.2f}" == "18.38" and f"{math.sqrt(2) * DROP / math.sqrt(12):.2f}" == "0.02"
FIRST = 8                                              # drops up to the first jump, made up


@figure("f3-01-problem-letter-by-drops", size=(FULL, 2.3), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two pieces of one course. Left: without the letter, the mass on the pan climbs drop by drop and passes 100.5 grams, where the "
            "display jumps from 100 to 101. Right: with the letter, the mass begins near 118.9 grams, climbs by 13 drops and passes 119.5 "
            "grams, where the display jumps from 119 to 120.")
def problem_letter_by_drops(cs):
    parts = ((cs[0], 100.5, FIRST, "without the letter", 100), (cs[1], 119.5, N, "with the letter", 119))
    for c, edge, drops, words, shown in parts:
        f = ph.Frame(c, (0, 16), (edge - 0.75, edge + 0.45))
        f.axes("", "", xticks=range(0, 17, 4), yticks=[edge - 0.5, edge], over=(0, 0), grid=False)
        c.text(f(16, edge - 0.96), "Drops", pos="left", gap=0)
        c.text(f(0, edge + 0.55), "Mass on the pan (g)", pos="right", gap=0)
        c.segment(f(0, edge), f(16, edge), color=MEAN, width=1.1, dash="dashed")
        c.text(f(0.4, edge + 0.32), f"display {shown + 1} g", pos="right", gap=0, color=READ)
        c.text(f(0.4, edge + 0.1), "jump", pos="right", gap=0, color=MEAN)
        c.text(f(15.6, edge - 0.55), f"display {shown} g", pos="left", gap=0, color=READ)
        start = edge - drops * DROP
        for k in range(drops + 1):
            c.segment(f(k, start + k * DROP), f(k + 1, start + k * DROP), color=LATER, width=1.8)
            if k < drops:
                c.segment(f(k + 1, start + k * DROP), f(k + 1, start + (k + 1) * DROP), color=LATER, width=0.6)
        c.caption = words
