"""F3, Chapter 7, fig:rep-problem-ten-wells. Ten small results with bars of one standard uncertainty; two are negative."""

from _f3_07 import READ, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

Z, U = [0.12, -0.05, 0.31, 0.08, 0.22, -0.11, 0.17, 0.04, 0.26, 0.06], 0.10
assert abs(mean(Z) - 0.110) < 1e-9 and abs(mean([max(z, 0) for z in Z]) - 0.126) < 1e-9
assert abs(mean([z for z in Z if z >= 0]) - 0.1575) < 1e-9 and abs(mean([max(z, 0.1) for z in Z]) - 0.158) < 1e-9
assert abs(mean([z if z >= 0.1 else 0.05 for z in Z]) - 0.133) < 1e-9 and abs(mean([z if z >= 0.1 else 0 for z in Z]) - 0.108) < 1e-9
assert abs(sum(z for z in Z if z < 0.1) - 0.02) < 1e-9


@figure("f3-07-problem-ten-wells", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Ten dots with upright bars of 0.1 to each side, for wells 1 to 10. The axis goes from minus 0.3 to 0.5 milligrams per litre. "
            "Eight dots lie above zero, up to 0.31. The dots of wells 2 and 6 lie below zero, at minus 0.05 and minus 0.11.")
def ten_wells(c):
    f = ph.Frame(c, (0, 10.6), (-0.28, 0.48))
    c.path([f(0, -0.28), f(0, 0.48)], color="ink", width=0.7)
    for y, t in ((-0.2, "−0.2"), (0, "0"), (0.2, "0.2"), (0.4, "0.4")):
        c.tick(f(0, y), (1, 0))
        c.text(f(0, y), t, pos="left", gap=4, size="footnotesize")
    c.path([f(0, 0), f(10.6, 0)], color="ink", width=0.8)
    for i, z in enumerate(Z, 1):
        c.segment(tuple(f(i, z - U)), tuple(f(i, z + U)), color=READ, width=1.3)
        c.point(f(i, z), color=READ, r=2.6)
        c.text(f(i, -0.33), str(i), gap=0, size="footnotesize")
    c.text(f(0, 0.545), "iron in mg/L", pos="right", gap=0)
    c.text(f(10.6, -0.41), "well", pos="left", gap=0)
