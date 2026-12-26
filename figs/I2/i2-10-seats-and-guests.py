"""I2, Chapter 10, fig:stb-seats. Six equal chairs: ways to come and ways to go for the first, the third and the sixth guest."""
from _i2 import STRUT, page

from chb.figlib import FULL, figure

H = 2.5
GUEST, WAY = "#1D4ED8", "#0F6868"


@figure("i2-10-seats-and-guests", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows of six chairs. First guest: all six chairs are free, six ways to come, one way to go. Third guest: four free chairs, four "
            "ways to come, three to go. Sixth guest: one free chair, one way to come, six to go.")
def seats(c):
    page(c, FULL, H)
    c.text((5.2, 6.0), STRUT + "chairs before the guest comes", gap=0, color="mutedtext")
    c.text((10.0, 6.0), STRUT + "ways to come", gap=0, color="mutedtext")
    c.text((12.4, 6.0), STRUT + "ways to go", gap=0, color="mutedtext")
    for r, (n, name) in enumerate(((1, "1st guest"), (3, "3rd guest"), (6, "6th guest"))):
        y = 4.45 - 1.85 * r
        c.text((0.2, y + 0.55), STRUT + name, pos="right", gap=0)
        for k in range(6):
            x = 2.6 + 0.95 * k
            c.path([(x, y), (x, y + 1.1)], color="#475569", width=1.6)
            c.path([(x, y + 0.5), (x + 0.5, y + 0.5), (x + 0.5, y)], color="#475569", width=1.6)
            if k < n - 1:
                c.circle((x + 0.3, y + 0.78), 0.2, fill=GUEST, color=GUEST, width=0.8)
            else:
                c.arrow((x + 0.3, y + 1.2), (x + 0.3, y + 0.62), color=WAY, width=1.4)
        c.label((10.0, y + 0.55), rf"\mathbf{{{7 - n}}}", pos="center", gap=0, color=WAY)
        c.label((12.4, y + 0.55), rf"\mathbf{{{n}}}", pos="center", gap=0, color=GUEST)
        if r < 2:
            c.segment((0.2, y - 0.38), (13.2, y - 0.38), color="light", width=0.8)
