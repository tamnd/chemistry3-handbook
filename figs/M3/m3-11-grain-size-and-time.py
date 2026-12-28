"""M3, Chapter 11, Section 11.5. The time for the same change against the size of the grains, in powers of ten."""

# names
from _m3 import CERAMIC, METAL, line, mark, page, powers, says, words

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("m3-11-grain-size-and-time", size=(FULL, H), kind="graph",
        alt="A graph with powers of ten on both sides. For grains of 0.1 to 10 micrometres two straight lines cross at 1 micrometre and the time one. The line for atoms along the borders goes from a ten-thousandth to ten thousand, the line for atoms through the crystal from a thousandth to a thousand.")
def draw(c):
    page(c, FULL, H)
    at = powers(c, (2.5, 1.75, 9.6, 6.1), (0.1, 10), (1e-4, 1e4), ((-1, "0.1"), (0, "1"), (1, "10")), ((-4, "0.0001"), (-2, "0.01"), (0, "1"), (2, "100"), (4, r"10\,000")), "size of the grains, µm", "time, 1 for grains of 1 µm")
    line(c, at, [(0.1, 1e-4), (10, 1e4)], colour=CERAMIC, width=2.0)
    line(c, at, [(0.1, 1e-3), (10, 1e3)], colour=METAL, width=2.0, dash="dashed")
    for d in (0.1, 0.5, 1.0):
        mark(c, *at(d, d**4))
    words(c, 9.8, at(10, 1e4)[1] - 0.05, ["along the borders,", "$t \\propto d^{\\,4}$"], pos="right", colour=CERAMIC)
    words(c, 9.8, at(10, 1e3)[1] - 0.55, ["through the crystal,", "$t \\propto d^{\\,3}$"], pos="right", colour=METAL)
    words(c, at(0.5, 0.0625)[0] + 0.25, at(0.5, 0.0625)[1] - 0.12, "one sixteenth", pos="right")
    says(c, 13.35, 0.3, "computed")
