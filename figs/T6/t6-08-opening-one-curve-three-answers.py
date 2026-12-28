"""T6, Chapter 8, opening. The record of test 3.1, and the pictures and numbers of three engineers."""

from _t6 import A, GREY, REAL, TANK, TUBE, panel, page, plot, says, tint, words
from _t6_01 import person
from _t6_08 import BAG, FULL, MEAN31, R31, disp_x, figure, pe_of, row_x, salt, same
from _vessels import tube

H = 3.3
ROWS = salt("3.1")
same(R31["n"], 1.6, 1)
same(row_x(2, R31["n"]), 0.727, 3)
same(disp_x(2, pe_of(R31["spread"])), 0.741, 3)
same(MEAN31, 0.716, 3)


def pot(c, x, w):
    y, h = 2.35, 0.75
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=TANK, width=1.8, fill=None)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.55), (x - w / 2, y + 0.55)], closed=True, color=None, width=0, fill=tint(TANK, 0.75))
    c.segment((x, y + 0.2), (x, y + 0.95), color="ink", width=1.2)
    c.segment((x - 0.2 * w, y + 0.2), (x + 0.2 * w, y + 0.2), color="ink", width=2.0)


@figure("t6-08-opening-one-curve-three-answers", size=(FULL, H), kind="graph",
        alt="At the top the measured curve of a stirred vessel: salt at the outlet against time, a steep rise and a long fall. Below it three engineers. The first draws a row of 1.6 tanks and says 0.727. The second draws a tube with arrows to the front and to the back and says 0.741. The third draws small bags and says 0.716.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (2.2, 5.55, 11.6, 7.5), (0, 900), (0, 6), (0, 300, 600, 900), (0, 3, 6), "time in s", "salt at the outlet in g/L", drop=0.72)
    c.path([at(t, v) for t, v in ROWS if t <= 900], color=REAL, width=2.0)
    says(c, 13.3, 7.6, "measured, test 3.1")
    for k, (x, name, value, colour) in enumerate(((2.25, "a row of 1.6 tanks", "0.727", TANK), (6.7, "a tube that smears", "0.741", TUBE), (11.15, "a crowd of bags", "0.716", BAG))):
        panel(c, x - 2.15, 1.55, x + 2.15, 4.35, None, colour)
        words(c, x, 4.02, name)
        words(c, x, 1.88, f"$X = {value}$", colour=colour)
        c.segment((x - 0.75, 1.5), (x - 0.95, 1.15), color=colour, width=1.0)
        person(c, x - 1.1, 0.1, 0.8, colour)
        if k == 0:
            pot(c, x - 0.85, 1.0)
            pot(c, x + 0.75, 0.6)
            c.arrow((x - 1.95, 2.75), (x - 1.45, 2.75), width=1.1)
            c.arrow((x - 0.25, 2.75), (x + 0.35, 2.75), width=1.1)
            c.arrow((x + 1.15, 2.75), (x + 1.85, 2.75), width=1.1)
        elif k == 1:
            tube(c, x - 1.4, 2.85, length=2.8, h=0.75, reach=0.35, left=lambda s: 0.25)
            for d in (-0.75, 0.75):
                c.arrow((x + d + 0.05, 2.98), (x + d + 0.5, 2.98), color=TUBE, width=1.2)
                c.arrow((x + d - 0.05, 2.72), (x + d - 0.5, 2.72), color=TUBE, width=1.2)
        else:
            for i in range(6):
                share = 0.72 ** i
                c.circle((x - 1.6 + 0.64 * i, 2.9), 0.25, color=BAG, width=1.4, fill=tint(A, 0.95 - 0.55 * share))
    c.segment((0.1, 0.1), (13.3, 0.1), color=GREY, width=0.8)
