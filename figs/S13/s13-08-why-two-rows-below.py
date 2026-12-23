"""S13, Chapter 8, fig:men-why-two-rows-below. The long form of the table with 32 columns, and the form for a page."""

from _s13 import page
from _s13_08_table import Z

from chb.figlib import FULL, figure, ptable, tint

INNER, REST = "#B45309", "#0F6868"


def box(c, x, y, w, h, inner):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="white", width=0.5, fill=tint(INNER if inner else REST, 0.35 if inner else 0.6))


@figure("s13-08-why-two-rows-below", size=(FULL, 3.2), kind="periodic-table",
        alt="Two outlines of the table. The upper one is 32 cells wide, and in the periods 6 and 7 fifteen coloured cells stand between the second and the "
            "last columns. The lower one is 18 cells wide, and the coloured cells stand in two rows below it. An arrow leads from the one to "
            "the other.")
def forms(c):
    page(c, FULL, 3.2)
    u, v = 0.36, 0.42
    for s, z in Z.items():
        inner = 57 <= z <= 71 or 89 <= z <= 103
        p, g = ptable.period(s), ptable.group(s)
        if inner:
            col = 3 + (z - 57 if z < 80 else z - 89)
        else:
            col = g if g <= 2 else g + 14
        box(c, 1.3 + u * (col - 1), 7.4 - v * p, u, v, inner)
        a, b = ptable.cell(s)
        box(c, 5.7 + u * (a - 1), 4.35 + v * b, u, v, inner)
    c.text((0.1, 7.75), "32 cells wide", pos="right", gap=0)
    c.text((0.1, 2.3), "18 cells wide,", pos="right", gap=0)
    c.text((0.1, 1.85), "as it is printed", pos="right", gap=0)
    c.arrow((4.6, 4.3), (4.6, 3.3), color=INNER, width=1.6)
    c.text((4.35, 3.75), "elements 57 to 71", pos="left", gap=0, size="footnotesize", color=INNER)
    c.text((4.35, 3.35), "and 89 to 103", pos="left", gap=0, size="footnotesize", color=INNER)
