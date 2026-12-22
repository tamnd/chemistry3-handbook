"""F3, Chapter 9, fig:fit-lab-line. The ten simulated fills with their line, and what is left when 0.997 g for each mL is taken away."""

from _f3_09 import LINE, dots, frame, near, straight
from _f3_09_lab import MARKS, MASS, TEN_FILLS, WATER

from chb.figlib import FULL, figure

F = TEN_FILLS
LIE = [m - WATER * k for k, m in zip(MARKS, MASS, strict=True)]
assert near(F.a + 10 * (F.b - WATER), -0.34, 2) and -0.4 < min(LIE) and max(LIE) < 0


@figure("f3-09-lab-line", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Left: ten simulated masses from 0.90 to 9.64 grams at the marks 1 to 10 millilitres, on a straight line. Right: the "
            "same masses minus 0.997 grams for each millilitre. They lie between -0.08 and -0.37 grams, and their line falls from "
            "-0.13 grams at zero to -0.34 grams at 10 millilitres.")
def lab_line(c, r):
    f = frame(c, (0, 10.6), (0, 10.6), (0, 0, 5.6, 4.2), x="x", y="y", xunit="mL", yunit="g", xticks=(0, 2, 4, 6, 8, 10),
              yticks=(0, 5, 10), xat=0)
    straight(f, F.a, F.b, 0.14, 10.4)
    dots(f, MARKS, MASS, r=2.2)
    c.caption = "mass and mark"
    g = frame(r, (0, 10.6), (-0.42, 0.06), (0, 0, 5.6, 4.2), x="x", y="y - 0.997x", xunit="mL", yunit="g",
              xticks=(0, 2, 4, 6, 8, 10), yticks=(-0.4, -0.3, -0.2, -0.1, 0), xat=-0.42)
    r.segment(g(0, 0), g(10.6, 0), width=0.8)
    straight(g, F.a, F.b - WATER, 0, 10.4, color=LINE)
    dots(g, MARKS, LIE, r=2.2)
    r.caption = "only the lie"
