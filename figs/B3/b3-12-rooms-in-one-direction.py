"""B3, Chapter 12, fig:pcr-rooms. Three rooms of a gene laboratory and the one direction through them."""

from _b3 import GREY, WRONG, cross
from _b3_01 import lines, panel, words
from _b3_12 import page, tube
from chb.figlib import FULL, figure

ROOMS = (("room 1", ["clean mixtures", "are made"], "#0F6868", 0), ("room 2", ["the sample", "is added"], "#B45309", 0), ("room 3", ["copies are", "looked at"], "#6D28D9", 0.75))


@figure("b3-12-rooms-in-one-direction", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three rooms side by side with arrows from the first to the third. In the first clean mixtures are made, in the second the sample is added, in the third the copies are looked at. An arrow back from the third to the first is crossed out in red.")
def rooms(c):
    page(c, FULL, 2.3)
    for k, (name, does, ink, glow) in enumerate(ROOMS):
        x = 0.1 + 4.75 * k
        panel(c, x, 1.55, x + 3.9, 5.7, ink, 0.94, 1.4)
        words(c, x + 1.95, 5.3, name, colour=ink)
        tube(c, x + 1.0, 2.35, 0.9, 1.9, glow=glow)
        lines(c, x + 2.65, 3.6, does)
        if k < 2:
            c.arrow((x + 3.98, 3.6), (x + 4.68, 3.6), color="ink", width=1.6)
    c.path([(11.6, 1.45), (11.6, 0.75), (2.1, 0.75)], color=GREY, width=1.1)
    c.arrow((2.1, 0.75), (2.1, 1.45), color=GREY, width=1.1)
    cross(c, 6.8, 0.75, 0.24, WRONG, 2.2)
    words(c, 6.8, 0.22, "nothing goes back", colour=WRONG)
