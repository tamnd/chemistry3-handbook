"""S15, Chapter 12, fig:sig-difference-adds-widths. Two readings, 118.4 g and 115.8 g, with the longest and the shortest difference."""

from _s15 import MARK, STRUT, page
from _s15_12 import SEEN, band, line

from chb.figlib import FULL, figure

A, B, HALF = 118.4, 115.8, 0.05
assert f"{A - B:.1f} {A - B + 2 * HALF:.1f} {A - B - 2 * HALF:.1f}" == "2.6 2.7 2.5"


@figure("s15-12-difference-adds-widths", size=(FULL, 1.95), kind="graph",
        alt=("A line from 115.5 g to 118.5 g with two short bands, one round 115.8 and one round 118.4. The longest arrow goes from the "
             "outer end of one band to the outer end of the other, 2.7 g. The shortest arrow goes between the inner ends, 2.5 g."))
def draw(c):
    page(c, FULL, 1.95)
    x = line(c, 0.8, 12.3, 0.75, 115.5, 118.5, (115.5, 116.0, 116.5, 117.0, 117.5, 118.0, 118.5), digits=1)
    for v, words in ((B, r"after: 115.8 $\pm$ 0.05"), (A, r"before: 118.4 $\pm$ 0.05")):
        band(c, x(v - HALF), x(v + HALF), 1.4, SEEN, 0.6)
        for s in (-HALF, HALF):
            c.segment((x(v + s), 1.7), (x(v + s), 3.5 if (s > 0) == (v == A) else 2.5), color="muted", width=0.5)
        c.text((x(v) + (0.6 if v == B else -0.6), 4.55), STRUT + words)
    c.arrow((x(B - HALF), 3.4), (x(A + HALF), 3.4), color=MARK, both=True)
    c.text((x(117.1), 3.7), STRUT + "longest: 2.7 g")
    c.arrow((x(B + HALF), 2.4), (x(A - HALF), 2.4), color=MARK, both=True)
    c.text((x(117.1), 2.7), STRUT + "shortest: 2.5 g")
