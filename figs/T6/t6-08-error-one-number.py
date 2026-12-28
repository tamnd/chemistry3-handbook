"""T6, Chapter 8, Section 8. Four digits, and the range that the same record supports."""

from _t6 import REAL, TANK, TUBE, WRONG, mark, page, rect, says, tint, words
from _t6_08 import FULL, READINGS, figure, row_x, same, test

H = 2.6
LOW = test("2.1")["x"]
OWN = test("2.1", READINGS["2.1"][0][1])
HIGH = test("2.1", READINGS["2.1"][0][1], stretch=OWN["tau"] / OWN["mean"])["x"]
same(LOW, 0.675, 3)
same(OWN["x"], 0.685, 3)
same(HIGH, 0.727, 3)
same(row_x(2, OWN["n"]), 0.7275, 4)


@figure("t6-08-error-one-number", size=(FULL, H), kind="graph",
        alt="Two rows over one axis for the conversion from 0.60 to 0.90. The upper row has a red line at 0.7275: the idea of the report. The lower row has a bar from 0.67 to 0.73: an honest answer. On the axis the ideal tank stands at 0.667 and the ideal tube at 0.865.")
def way(c):
    page(c, FULL, H)
    x = lambda v: 2.6 + 9.6 * (v - 0.6) / 0.3  # noqa: E731
    y = 1.75
    c.path([(x(0.6) - 0.2, y), (x(0.9) + 0.4, y)], arrow="->", width=1.1)
    for v in (0.6, 0.7, 0.8, 0.9):
        c.segment((x(v), y - 0.09), (x(v), y), width=0.9)
        words(c, x(v), y - 0.35, f"{v:.2f}")
    words(c, x(0.75), y - 0.8, "conversion $X$", colour="mutedtext")
    words(c, 0.2, 5.25, ["the idea", "of the report"], pos="right", colour=WRONG)
    c.segment((x(0.7275), 4.75), (x(0.7275), 5.75), color=WRONG, width=1.6)
    words(c, x(0.7275) + 0.2, 5.25, "0.7275, four digits", pos="right", colour=WRONG)
    words(c, 0.2, 3.65, ["an honest", "answer"], pos="right", colour=REAL)
    rect(c, x(0.67), 3.35, x(0.73), 3.95, colour=REAL, width=1.6, fill=tint(REAL, 0.6))
    words(c, x(0.73) + 0.2, 3.65, "0.67 to 0.73, and what is missing", pos="right", colour=REAL)
    for v, name, colour in ((2 / 3, "ideal tank", TANK), (0.8647, "ideal tube", TUBE)):
        mark(c, x(v), y, colour=colour, r=0.1)
        words(c, x(v), y + 0.42, name, colour=colour)
    says(c, 13.3, 0.3, "computed from the record of test 2.1")
