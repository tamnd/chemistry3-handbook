"""T6, Chapter 8, the milestone. All predictions for test 3.1 on one axis."""

from _t6 import GREY, REAL, TANK, TUBE, mark, page, rect, says, tint, words
from _t6_08 import FLOW31, FULL, MEAN31, OWN31, R31, disp_x, figure, pe_of, row_x, same

H = 3.2
OURS = ((R31["x"], "the record as it stands", 0.60), (OWN31["x"], "the zero from the probe", 0.62), (FLOW31, "the flow put right", 0.70), (MEAN31, "bags, mean set to $\\tau$", 0.72), (row_x(2, R31["n"]), "a row of 1.6 tanks", 0.73), (disp_x(2, pe_of(R31["spread"])), "a tube that smears", 0.74))
for _v, _, _p in OURS:
    same(_v, _p, 2)


@figure("t6-08-range-not-point", size=(FULL, H), kind="graph",
        alt="An axis for the conversion from 0.55 to 0.90. Six predictions for test 3.1, one above the other: 0.60 for the record as it stands, 0.62 with the zero from the probe, 0.70 with the flow put right, 0.72 for bags with the mean set to the space time, 0.73 for a row of 1.6 tanks and 0.74 for a tube that smears. A pale band runs from 0.60 to 0.74. On the axis are the ideal tank at 0.667 inside the band, two tanks at 0.750 and the ideal tube at 0.865 outside.")
def way(c):
    page(c, FULL, H)
    x = lambda v: 1.0 + 11.4 * (v - 0.55) / 0.35  # noqa: E731
    y = 2.35
    rect(c, x(OURS[0][0]), y, x(OURS[-1][0]), 7.0, colour=None, width=0, fill=tint(REAL, 0.82))
    c.path([(x(0.55), y), (x(0.90) + 0.4, y)], arrow="->", width=1.1)
    for v in (0.6, 0.7, 0.8, 0.9):
        c.segment((x(v), y - 0.09), (x(v), y), width=0.9)
        words(c, x(v), y - 0.35, f"{v:.2f}")
    words(c, x(0.85), y - 0.8, "conversion $X$", colour="mutedtext")
    for k, (v, name, shown) in enumerate(OURS):
        yy = 6.55 - 0.6 * k
        mark(c, x(v), yy, colour=REAL)
        c.segment((x(v) + 0.12, yy), (x(0.74) + 0.2, yy), color=GREY, width=0.6)
        words(c, x(0.74) + 0.3, yy, f"{shown:.2f}  {name}", pos="right")
    for v, name, colour in ((2 / 3, "ideal tank", TANK), (0.75, "two tanks", TANK), (0.8647, "ideal tube", TUBE)):
        mark(c, x(v), y, colour=colour, r=0.1)
        words(c, x(v), y - 1.2 if v != 0.8647 else y + 0.38, name, colour=colour)
        if v != 0.8647:
            c.segment((x(v), y - 0.12), (x(v), y - 0.98), color=colour, width=0.8)
    says(c, 13.3, 0.35, "computed from the record of test 3.1, two chances")
