"""I2, Chapter 3, fig:cis-summary. What each result does to the three shapes."""

from _i2_03 import cross, hook, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = (("two forms of four and two, never a third", "??+"), ("two hands with three en", "xx+"), ("two hands without any carbon", "xx+"))


@figure("i2-03-summary-what-counts-prove", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A table. Two forms of four and two, and never a third: hexagon and prism unlikely, octahedron fits. Two hands with three en: hexagon and prism ruled "
            "out, octahedron fits. Two hands without any carbon: again hexagon and prism ruled out, octahedron fits.")
def summary_what_counts_prove(c):
    page(c, FULL, 1.85)
    t = tb.Table(c, [[words, "", "", ""] for words, _ in ROWS], head=["what was found", "hexagon", "prism", "octahedron"], height=1.05,
                 widths=[6.9, 1.9, 1.9, 2.4], at=(0.12, 4.45), align=["left", "center", "center", "center"])
    for i, (_, marks) in enumerate(ROWS):
        for k, m in enumerate(marks):
            x, y = t.center(i, k + 1)
            if m == "x":
                cross(c, x, y, r=0.17)
            elif m == "+":
                hook(c, x, y, r=0.2)
            else:
                c.text((x, y), r"\strut\textbf{?}", gap=0, color="#B45309")
