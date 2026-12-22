"""P1, Chapter 5, fig:lin-sun-dark-lines. The light of the sun with eight of its dark lines, under it the bright lines of
three elements from the table. All places from sansonetti2005, in air."""

from _p1_05 import CODES, NAMES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

CA = ((393.37, 1.0), (396.85, 1.0), (422.67, 0.8))
ROWS = (("Na", CODES["Na"]), ("Ca", CA), ("H", CODES["H"]))


@figure("p1-05-sun-dark-lines", size=(FULL, 2.7), kind="spectrum", aspect="auto",
        alt="Above, a rainbow band with dark lines. Below, three dark strips with the bright lines of sodium, calcium and "
            "hydrogen. Each dark line of the band stands over a bright line in one of the strips.")
def sun_dark_lines(c):
    x0, x1 = 2.2, 13.3
    Strip(c, x0, x1, 3.0, 4.3).band().dark([w for _, row in ROWS for w, _ in row], width=1.1)
    c.text((x0 - 0.15, 3.65), "the sun", pos="left", gap=0)
    for i, (el, row) in enumerate(ROWS):
        y = 2.05 - 0.8 * i
        s = Strip(c, x0, x1, y, y + 0.6).ground().lines(row, width=1.6)
        c.text((x0 - 0.15, y + 0.3), {**NAMES, "Ca": "calcium"}[el], pos="left", gap=0)
    s.scale()
