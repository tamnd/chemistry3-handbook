"""E1, Chapter 2, fig:hai-electrons. Merino wool and a human hair under one electron microscope: photos/hair-and-wool-electrons."""

from _e1 import page
from _e1_02 import STRUT

from chb.figlib import FULL, figure, photo

WIDTH, POINTS, BAR = 9.0, 1200, 469                     # cm, and the picture and its 50 micrometres in picture points
UM = WIDTH * BAR / POINTS / 50                          # cm for one micrometre
WOOL, HAIR = (73, 219), (326, 873)                      # the edges of the two fibres in the middle of the picture, in picture points


@figure("e1-02-hair-under-electrons", size=(FULL, 3.0), kind="photograph",
        alt="A grey picture of an electron microscope with two fibres from left to right. The upper one is thin, and one scale goes nearly round it. The lower "
            "one is nearly four times as wide, with many thin edges of scales across it. A bar shows 50 micrometres.")
def under_electrons(c):
    page(c, FULL, 3.0)
    top = 7.4
    p = photo.show(c, photo.read("photos/hair-and-wool-electrons"), width=WIDTH, at=(0.1, top), bar=False, credit=False)
    high = p.photo.height * WIDTH / POINTS
    for (a, b), name in ((WOOL, "wool"), (HAIR, "human hair")):
        y0, y1 = top - b * WIDTH / POINTS, top - a * WIDTH / POINTS
        x = WIDTH + 0.35
        c.segment((x, y0), (x, y1), color="ink", width=1.0)
        for y in (y0, y1):
            c.segment((x - 0.1, y), (x + 0.1, y), color="ink", width=1.0)
        wide = (b - a) / BAR * 50
        c.text((x + 0.25, (y0 + y1) / 2 + 0.23), STRUT + name, pos="right", gap=0)
        c.text((x + 0.25, (y0 + y1) / 2 - 0.23), rf"about \qty{{{wide:.0f}}}{{\micro m}}", pos="right", gap=0, color="mutedtext")
    y = top - high - 0.3
    c.segment((0.1, y), (0.1 + 50 * UM, y), color="ink", width=2.0)
    c.text((0.3 + 50 * UM, y), r"\qty{50}{\micro m}", pos="right", gap=0)
