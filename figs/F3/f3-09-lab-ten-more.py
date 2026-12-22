"""F3, Chapter 9, fig:fit-lab-ten-more. The first ten simulated fills, and ten more at the two ends, each with its line."""

from _f3_09 import dots, frame, straight
from _f3_09_lab import END_FILLS, ENDS, MARKS, MASS, MASS_ENDS, TEN_FILLS, WATER

from chb.figlib import FULL, figure

FIRST = [m - WATER * k for k, m in zip(MARKS, MASS, strict=True)]
MORE = [m - WATER * k for k, m in zip(ENDS, MASS_ENDS, strict=True)]
assert -0.48 < min(FIRST + MORE) and max(FIRST + MORE) < 0


@figure("f3-09-lab-ten-more", size=(FULL, 2.5), panels=2, cols=2, kind="graph",
        alt="Two graphs of the mass minus 0.997 grams for each millilitre, against the mark. Left, ten simulated fills at the marks 1 to 10. "
            "Right, five at 1 and five at 10 millilitres. The two lines fall by nearly the same slope, 0.021 and 0.022 grams for each millilitre.")
def ten_more(a, b):
    for c, xs, ys, line, name in ((a, MARKS, FIRST, TEN_FILLS, "one at each mark"), (b, ENDS, MORE, END_FILLS, "five at each end")):
        f = frame(c, (0, 10.6), (-0.48, 0.06), (0, 0, 5.6, 3.9), x="x", y="y - 0.997x", xunit="mL", yunit="g",
                  xticks=(0, 2, 4, 6, 8, 10), yticks=(-0.4, -0.3, -0.2, -0.1, 0), xat=-0.48)
        c.segment(f(0, 0), f(10.6, 0), width=0.8)
        straight(f, line.a, line.b - WATER, 0, 10.4)
        dots(f, xs, ys, r=2.2)
        c.caption = name
