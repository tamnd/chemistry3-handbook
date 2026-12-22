"""F2, Chapter 9, fig:tlc-problem-plate-with-ruler. A plate to measure, beside a ruler whose zero is at the end of the plate."""

from _f2_09 import page, ruler
from _f2_09_plate import plate

from chb.figlib import WIDE, figure

READ = (23, 49, 62)            # the middles of the spots on the ruler; the start line is at 10 and the front at 75
START, WAY = 10, 65
assert [round((r - START) / WAY, 3) for r in READ] == [0.2, 0.6, 0.8]


@figure("f2-09-problem-plate-with-ruler", size=(WIDE, 2.85), kind="apparatus",
        alt="A plate with a start line, three dark spots and a front line stands beside a ruler in millimetres. The zero of the ruler is at the lower end of the plate.")
def problem_plate(c):
    page(c, WIDE, 2.85)
    k = 0.08
    p = plate(c, (3.9, 0.4), k, w=26, h=82, start=START, front=WAY, spots=[(13, r - START, 1.0, 2.6) for r in READ])
    ruler(c, p(26, 0)[0] + 0.04, 0.4, k, 80)
    for y, words in ((WAY, "front"), (0, "start line")):
        c.segment(p(0, y), (3.4, p(0, y)[1]), color="muted", width=0.6)
        c.text((3.3, p(0, y)[1]), words, pos="left", gap=0, size="footnotesize")
    c.text((p(26, 0)[0] + 1.0, 6.4), "millimetres", pos="right", gap=0, size="footnotesize")
