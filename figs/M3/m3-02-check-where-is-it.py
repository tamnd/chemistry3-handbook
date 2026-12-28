"""M3, Chapter 2, Section 2.1. Where are the hair, the grain and the cell?"""

# names
import math

from _m3 import PULL, page, says, words

from chb.figlib import FULL, figure
# end

H = 1.45


@figure("m3-02-check-where-is-it", size=(FULL, H), kind="graph",
        alt="A line of lengths from 0.1 nm to 10 cm in steps of ten, with three arrows A, B and C that have no name. A stands at 20 micrometres, B at 0.29 nm and C at 70 micrometres.")
def draw(c):
    page(c, FULL, H)
    def at(m):
        return 0.75 + 1.32 * (math.log10(m) + 10)

    for p in range(-10, 0):
        c.segment((at(10.0**p), 1.42), (at(10.0**p), 1.68), width=1.0)
    for p, w in ((-10, "0.1 nm"), (-9, "1 nm"), (-8, "10 nm"), (-7, "0.1 µm"), (-6, "1 µm"), (-5, "10 µm"), (-4, "0.1 mm"), (-3, "1 mm"), (-2, "1 cm"), (-1, "10 cm")):
        words(c, at(10.0**p), 1.12, w, colour="mutedtext")
    c.path([(0.4, 1.55), (13.2, 1.55)], arrow="->", width=1.4)
    for m, w in ((20e-6, "A"), (0.29e-9, "B"), (70e-6, "C")):
        c.path([(at(m), 2.75), (at(m), 1.65)], arrow="->", color=PULL, width=1.8)
        words(c, at(m), 3.02, w)
    says(c, 13.35, 0.35, "drawn, for the question")
