"""S2, Chapter 9, fig:drp-add-a-drop. A circle on baking paper with 2, 6, 10 and 11 drops: the last hill goes over the line.

It is the still twin of interactive/add-a-drop, and the places and sizes are the same there."""

from _s2 import CM, Art, box, page
from _s2_09 import BAKING, BAKING_LINE, drops_hill, line_through, ring, spill

from chb.figlib import FULL, figure

COLOURS = "real"
MM, LINE, DEEP = 0.192, 15.0, 0.34


@figure("s2-09-add-a-drop", size=(FULL, 1.75), kind="drawing",
        alt="Four circles of the same size on baking paper, with the numbers 2, 6, 10 and 11. Two drops are a small hill in the middle. Six drops are wider. Ten drops fill the circle almost to its line. "
            "With eleven drops the hill goes over the line.")
def add_a_drop(c):
    page(c, FULL, 1.75)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, CM * 1.75 - 0.05, 0.3), BAKING, BAKING_LINE, 1.0)
    for k, n in enumerate((2, 6, 10, 11)):
        x = 1.75 + 3.32 * k
        b = Art(c, (x, 2.3))
        ring(b, LINE * MM, DEEP)
        drops_hill(b, n, MM, DEEP)
        if n == 11:
            spill(b, (0.95, -0.42), 0.22, n, MM, DEEP)
            line_through(b, LINE * MM, DEEP)
        a.word((x, 0.75), rf"\textbf{{{n}}}", "Large")
