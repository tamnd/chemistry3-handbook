"""T2, Chapter 1, fig:stw-ladder-of-ways. Five ways of life on a ladder in powers of ten, with the clock for sugar."""

from _t2 import GREY, MOLECULES, SUGAR, WATER, WRONG, words
from _t2_01 import clock, page, rect

from chb.figlib import FULL, figure

YEAR = 3.156e7
ROWS = (("through a bacterium", 1e-6, "1 µm", "1 ms", False), ("through a cell", 1e-5, "10 µm", "0.1 s", False),
        ("to the middle of a thin worm", 5e-5, "0.05 mm", "2.4 s", False), ("through a finger", 1e-2, "1 cm", "27 h", True),
        ("from the lungs to the toes", 1.5, "1.5 m", "69 years", True))
assert round(clock(5e-5), 1) == 2.4 and round(clock(1.5) / YEAR) in (68, 69)


@figure("t2-01-ladder-of-ways", size=(FULL, 3.4), kind="drawing",
        alt="A ladder of five ways. Through a bacterium 1 micrometre takes 1 millisecond, through a cell 0.1 seconds, to the middle "
            "of a thin worm 2.4 seconds, through a finger 27 hours, from the lungs to the toes 69 years. A dashed line stands over "
            "the worm.")
def views(c):
    page(c, FULL, 3.4)
    c.segment((5.3, 0.75), (5.3, 7.9), color=GREY, width=2.0)
    c.segment((9.1, 0.75), (9.1, 7.9), color=GREY, width=2.0)
    words(c, 5.1, 8.25, "the way", pos="left")
    words(c, 7.2, 8.25, "its length", colour=WATER)
    words(c, 9.4, 8.25, "the time of the clock", pos="right", colour=SUGAR)
    for i, (name, way, length, time, far) in enumerate(ROWS):
        y = 1.25 + 1.2 * i + (0.95 if far else 0)
        rect(c, 5.3, y - 0.32, 9.1, y + 0.32, colour=GREY, fill=WRONG if far else MOLECULES, k=0.8, width=0.9)
        words(c, 7.2, y, length)
        words(c, 5.1, y, name, pos="left")
        words(c, 9.4, y, time, pos="right", colour=SUGAR)
    c.segment((0.4, 4.75), (13.1, 4.75), color="ink", width=1.0, dash="dashed")
    words(c, 13.1, 5.1, "something must flow", pos="left", colour=WRONG)
    words(c, 13.1, 4.4, "diffusion is enough", pos="left", colour=MOLECULES)
