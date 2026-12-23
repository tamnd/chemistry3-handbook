"""S2, Chapter 1, fig:pud-ring-by-ring. The puddle gets smaller: four lines of chalk and a clock for each. The still picture shows the time of the last line."""

from _s2 import INK, YARD, YARD_LINE, Art, box, clock, page, pool, rim
from _s2_01 import ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-ring-by-ring", size=(FULL, 2.8), kind="drawing",
        alt="A small puddle lies on the ground inside four lines of chalk. The lines have the numbers one to four from the outside to the inside, and the "
            "puddle fills only line four. On the right are four clocks with the same numbers: nine o'clock, eleven o'clock, one o'clock and three o'clock.")
def ring_by_ring(c):
    page(c, FULL, 2.8)
    a = Art(c)
    a.shape(box(0.05, 0.05, 9.3, 7.05, 0.3), YARD, YARD_LINE, 1.2)
    p = a.sub((4.65, 3.5), 4.1)
    for k in (1.0, 0.75, 0.5):
        ring(p, rim(k))
    pool(p, rim(0.25), shine=False)
    ring(p, rim(0.25))
    for n, k in enumerate((1.0, 0.75, 0.5, 0.25), 1):
        c.text((4.65 + 4.1 * k - 0.52, 3.45), rf"\textbf{{{n}}}", size="LARGE", color=INK)
    for n, h in enumerate((9, 11, 1, 3)):
        x, y = 10.45 + 2.05 * (n % 2), 5.75 - 3.5 * (n // 2)
        clock(Art(c, (x, y), 0.92), h)
        c.text((x, y - 1.45), rf"\textbf{{{n + 1}}}", size="LARGE", color=INK)
