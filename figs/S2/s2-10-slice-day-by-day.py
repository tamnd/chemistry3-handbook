"""S2, Chapter 10, fig:wtr-slice-day-by-day. A slice of apple on its line on five days."""

from _s2 import INK, Art, box, page
from _s2_10 import line_of, slice_of

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-slice-day-by-day", size=(FULL, 1.7), kind="drawing",
        alt="Five pictures of the same slice of apple on a sheet of paper, with the numbers 1 to 5. A line of pencil is round each one, and all lines have "
            "the same size. On day 1 the slice fills the line. From day to day the slice is smaller, and the gap to the line is wider.")
def slice_day_by_day(c):
    page(c, FULL, 1.7)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.4, 2.54 * 1.7 - 0.05, 0.2), "#FFFFFF", "#8C96A3", 1.2)
    for k, dry in enumerate((0.0, 0.4, 0.65, 0.85, 1.0)):
        x = 1.42 + 2.65 * k
        q = Art(c, (x, 2.65), 1.16)
        line_of(q)
        slice_of(q, dry)
        c.text((x, 0.75), rf"\textbf{{{k + 1}}}", size="LARGE", color=INK)
