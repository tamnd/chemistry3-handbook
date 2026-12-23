"""A2, Chapter 7, fig:shi-lab-sheets-b. Sheets C and D of the lab with the ruler: two mixtures, invented."""

from _a2_07 import AXIS, FULL, Sheet, figure, page, paper, tag, triangle


def sheet(c, y0, letter, signals, name):
    """One sheet of the lab: squared paper of 0.25 cm, an axis with 1.5 cm for each ppm, and signals as triangles."""
    x0 = 0.73
    paper(c, x0, x0 + 12, y0, y0 + 3.25)
    s = Sheet(c, (x0, x0 + 12, y0, y0 + 3.25), 8, 0, "proton", range(9), name, mark=False)
    for shift, base, height, area in signals:
        assert triangle(c, s.x(shift), y0, base, height) == area
    tag(c, x0 + 0.5, y0 + 2.75, letter, colour="ink", r=0.3)
    return s


@figure("a2-07-lab-sheets-mixed", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="Two sheets on squared paper with an axis from 8 to 0 ppm and triangles at 7.07, 2.31 and 1.43. On sheet C they cover 8, 12 and "
            "24 squares, and on sheet D 12, 18 and 12 squares.")
def mixed(c):
    page(c, FULL, 3.55)
    sheet(c, 5.35, "C", ((7.07, 4, 4, 8), (2.31, 4, 6, 12), (1.43, 6, 8, 24)), "")
    sheet(c, 1.1, "D", ((7.07, 4, 6, 12), (2.31, 4, 9, 18), (1.43, 6, 4, 12)), AXIS)
