"""F3, Chapter 8, fig:two-problem-iron-methods. Five samples of river water by two methods (made-up numbers)."""

from _f3_08 import AIR, MADE, deviation, freedom, gap_of, mean, of_mean, p_of_t

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = [2.1, 3.8, 5.2, 6.9, 8.4], [2.4, 4.0, 5.6, 7.1, 8.8]
D = [round(b - a, 1) for a, b in zip(A, B, strict=True)]
assert D == [0.3, 0.2, 0.4, 0.2, 0.4] and f"{mean(D):.2f} {deviation(D):.2f} {mean(D) / of_mean(D):.1f}" == "0.30 0.10 6.7"
assert f"{p_of_t(mean(D) / of_mean(D), 4):.4f}" == "0.0026" and f"{gap_of(A, B)[2]:.2f} {gap_of(A, B)[1]:.2f}" == "0.19 1.58"
assert f"{p_of_t(gap_of(A, B)[2], freedom(A, B)):.2f}" == "0.85"


@figure("f3-08-problem-iron-methods", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="The iron in five samples, from about 2 to 9 milligrams per litre, rising from sample to sample. In each sample the dot of "
            "the new method is a little above the dot of the old one.")
def problem_iron_methods(c):
    f = ph.Frame(c, (0, 7.2), (-1.4, 10.4))
    c.path([f(0.4, 0), f(5.6, 0)], width=0.8)
    c.path([f(0.4, 0), f(0.4, 10)], width=0.8)
    for v in range(0, 11, 2):
        c.path([f(0.33, v), f(0.4, v)], width=0.7)
        c.text(f(0.33, v), str(v), pos="left", gap=3)
    c.text(f(0.5, 10), "iron, mg/L", pos="right", gap=0)
    for k, (a, b) in enumerate(zip(A, B, strict=True), 1):
        c.tick(f(k, 0))
        c.text(f(k, 0), str(k), pos="below", gap=3)
        c.point(f(k - 0.09, a), color=MADE, r=2.2)
        c.point(f(k + 0.09, b), color=AIR, r=2.2)
    c.text(f(5.35, 9.0), "new method", pos="right", gap=0, color=AIR)
    c.text(f(5.35, 7.9), "old method", pos="right", gap=0, color=MADE)
    c.text(f(3, -2.5), "sample", pos="center")
