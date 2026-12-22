"""F3, Chapter 8, fig:two-sleep-pairs. Ten patients with two drugs: as two lists of dots, and with a line for each patient."""

from _f3_08 import AIR, DRUG_1, DRUG_2, GAP, MADE, OTHER, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

UP = sum(b > a for a, b in zip(DRUG_1, DRUG_2))
assert UP == 9 and sum(a == b for a, b in zip(DRUG_1, DRUG_2)) == 1


@figure("f3-08-sleep-pairs", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two panels with an axis from minus 2 to 6 hours. In the first, ten dots for drug 1 and ten for drug 2 overlap for the "
            "most part. In the second, a line joins the two dots of each patient; nine lines go up and one is level.")
def sleep_pairs(c):
    f = ph.Frame(c, (-0.55, 7.2), (-2.6, 6.3))
    for v in (-2, 0, 2, 4, 6):
        c.path([f(-0.08, v), f(0, v)], width=0.7)
        c.text(f(-0.08, v), str(v).replace("-", "\u2212"), pos="left", gap=2)
    c.path([f(0, -2), f(0, 6.1)], width=0.8)
    c.text(f(0.1, 6.1), "gain in sleep, h", pos="right", gap=0)
    for x0, joined in ((0, False), (3.7, True)):
        c.path([f(x0, 0), f(x0 + (2.2 if joined else 3.2), 0)], width=0.5, color="muted", dash="dashed")
        one, two = x0 + 0.8, x0 + 2.3
        for a, b in zip(DRUG_1, DRUG_2):
            if joined:
                c.path([f(one, a), f(two, b)], color=GAP if b > a else OTHER, width=0.9)
            c.point(f(one, a), color=AIR, r=2.2)
            c.point(f(two, b), color=MADE, r=2.2)
        if not joined:
            for x, v, colour in ((one, mean(DRUG_1), AIR), (two, mean(DRUG_2), MADE)):
                c.segment(f(x - 0.28, v), f(x + 0.28, v), color=colour, width=1.4)
        else:
            c.text(f(one - 0.12, DRUG_1[6]), "patient 7", pos="left", size="footnotesize")
            c.text(f(two + 0.12, DRUG_2[3]), "patient 4", pos="right", size="footnotesize")
            c.text(f(two + 0.12, DRUG_2[8]), "patient 9", pos="right", size="footnotesize")
        c.text(f(one, -2.35), "drug 1", pos="center", color=AIR)
        c.text(f(two, -2.35), "drug 2", pos="center", color=MADE)
    c.text(f(1.55, -3.05), "(a) two lists", pos="center", size="footnotesize")
    c.text(f(5.25, -3.05), "(b) ten patients", pos="center", size="footnotesize")
