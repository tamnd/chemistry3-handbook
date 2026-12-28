"""Q2, Chapter 5, fig:sad-lab-sheet. The sheet of the paper lab: one hundred heights of an invented land, and no lines."""
from _q2_05 import FULL, figure, page, sheet


@figure("q2-05-lab-map-with-heights", size=(FULL, 3.6), kind="graph",
        alt="A sheet of 10 by 10 small dots with the letters A to J along the top and the numbers 1 to 10 at the side. At each dot stands a height in metres, from 14 to 109. The numbers at the edge are the largest, and there are three groups of small numbers inside.")
def chart(c):
    page(c, FULL, 3.6)
    w, h, x0, y1 = 1.24, 0.865, 1.1, 8.35
    low = {}
    for i in range(10):
        c.text((x0 + i * w, y1 + 0.5), chr(65 + i), size="footnotesize", color="muted")
        c.text((x0 - 0.62, y1 - i * h), str(i + 1), pos="left", gap=0, size="footnotesize", color="muted")
        for j in range(10):
            z = round(float(sheet(i, 9 - j)))
            low[chr(65 + i) + str(j + 1)] = z
            p = (x0 + i * w, y1 - j * h)
            c.point(p, color="ink", r=1.1)
            c.text((p[0] + 0.1, p[1] - 0.2), "$%d$" % z, pos="right", gap=0)
    assert (low["C3"], low["H4"], low["F8"], low["D6"], low["G6"], low["E5"], low["D4"], low["E4"]) == (14, 18, 20, 68, 46, 76, 33, 57)
    assert min(low.values()) == 14 and max(low.values()) == 109
