"""S2, Chapter 1, fig:pud-problem-three-rings. Three lines of chalk round a small puddle, with numbers from the outside to the inside."""

from _s2 import INK, YARD, YARD_LINE, Art, box, page, pool, rim
from _s2_01 import ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-problem-three-rings", size=(FULL, 2.8), kind="drawing",
        alt="Three lines of chalk on the ground, one inside the other. The largest line has the number 1, the next the number 2, and the smallest the "
            "number 3. A small puddle lies in the middle, inside line 3.")
def problem_three_rings(c):
    page(c, FULL, 2.8)
    a = Art(c)
    h = 2.54 * 2.8
    a.shape(box(0.05, 0.05, 13.41, h - 0.05, 0.3), YARD, YARD_LINE, 1.2)
    p = a.sub((6.73, 3.55), 5.2)
    wide = [(1.08 * x, 1.3 * y) for x, y in rim(1.0)]
    for n, k in enumerate((1.0, 0.7, 0.4), 1):
        q = [(k * x, k * y) for x, y in wide]
        ring(p, q)
        c.text((6.73 + 5.2 * 1.08 * 0.86 * k, 3.6), rf"\textbf{{{n}}}", size="LARGE", color=INK)
    pool(p, [(0.2 * x, 0.2 * y) for x, y in wide], shine=False)
