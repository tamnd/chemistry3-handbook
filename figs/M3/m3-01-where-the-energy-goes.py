"""M3, Chapter 1, Section 1. Three ways to spend the energy of a fall."""

# names
from _m3 import CERAMIC, GREY, LINE, METAL, POLYMER, page, rect, says, words
from _m3_01 import ENERGY, G, MASS

from chb.figlib import FULL, figure, tint
# end

H = 1.95
ROWS = ((r"the fall brings", ENERGY, r"1.86 J", GREY), (r"a jump back, 20 cm high", MASS * G * 0.20, r"0.37 J", POLYMER),
        (r"a dent of 1 mm³ in the frame", 0.241, r"0.24 J", METAL), (r"a star, 50 cm of cracks", 0.0024, r"0.0024 J", CERAMIC))


@figure("m3-01-where-the-energy-goes", size=(FULL, H), kind="graph", aspect="auto",
        alt="Four level bars drawn to one scale. The fall brings 1.86 joules, a jump back takes 0.37, a dent of one cubic millimetre 0.24, and the star of cracks 0.0024, a bar that is only a line.")
def draw(c):
    page(c, FULL, H)
    x0, scale = 5.3, 6.3 / ENERGY
    c.segment((x0, 0.55), (x0, 4.6), color=LINE, width=1.0)
    for k, (name, e, number, colour) in enumerate(ROWS):
        y = 4.1 - 1.0 * k
        words(c, x0 - 0.1, y, name, pos="left", gap=1)
        rect(c, x0, y - 0.27, x0 + scale * e, y + 0.27, colour=colour, width=0.6, fill=tint(colour, 0.45))
        words(c, x0 + scale * e + 0.1, y, number, pos="right", gap=1)
    says(c, 13.35, 0.22, "computed, to one scale")
