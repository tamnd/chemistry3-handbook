"""T6, Chapter 8, Section 3. The curve of a closed tube with dispersion for five Peclet numbers."""

from _t6 import TANK, TUBE, curve, page, plot, says, words
from _t6_08 import FULL, disp_e, figure, same

H = 3.1
TOPS = ((1, 0.29, 0.91), (5, 0.63, 0.98), (20, 0.87, 1.44), (60, 0.95, 2.29), (200, 0.985, 4.04))
for _p, _x, _y in TOPS:
    same(max(disp_e(0.005 * i, _p) for i in range(10, 300)), _y, 2)
SHADE = (TANK, "#3E6D96", "#8A7A5E", "#B2682F", TUBE)


@figure("t6-08-peclet-family", size=(FULL, H), kind="graph",
        alt="Five curves of a tube with different strengths of spreading. For a Peclet number of 1 the curve rises at once and falls slowly, nearly like a stirred tank. For 5, 20 and 60 the hill gets narrower and moves to the mean. For 200 it is a high narrow peak at the mean.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 11.6, 6.4), (0, 2.5), (0, 4.2), (0, 0.5, 1, 1.5, 2, 2.5), (0, 1, 2, 3, 4), "time in units of $\\tau$", "$\\tau E$")
    for (p, _, _), colour in zip(TOPS, SHADE, strict=True):
        curve(c, at, lambda x, p=p: max(0.0, disp_e(x, p)), 0.02, 2.5, colour, width=2.0, n=400)
    for p, u, x, y, colour in ((200, 1.04, 6.7, 6.1, SHADE[4]), (60, 1.07, 6.7, 4.6, SHADE[3]), (20, 1.18, 7.3, 3.7, SHADE[2]), (5, 1.45, 8.3, 2.95, SHADE[1])):
        c.segment((x - 0.1, y), at(u, disp_e(u, p)), color=colour, width=0.9)
        words(c, x, y, f"Pe = {p}", pos="right", colour=colour)
    words(c, 1.6, 3.35, "Pe = 1", pos="right", colour=TANK)
    says(c, 13.3, 0.3, "computed for a closed tube")
