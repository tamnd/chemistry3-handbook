"""M3, Chapter 4, section 1. Three wires and three loads, for a check question."""

# names
from _m3 import LINE, METAL, PULL, page, rect, says, words
from _m3_04 import kind

from chb.figlib import FULL, figure, tint
# end

H = 2.2


@figure("m3-04-check-which-wire", size=(FULL, H), kind="drawing",
        alt="Three wires of the same length hang from a beam. Wire a is 1 millimetre wide and carries 5 kilograms. Wire b is 2 millimetres wide and carries 10 kilograms. Wire c is 2 millimetres wide and carries 16 kilograms.")
def wires(c):
    page(c, FULL, H)
    rect(c, 1.2, 5.0, 12.2, 5.25, colour=LINE, fill=tint(LINE, 0.5))
    for x, name, w, load in ((2.7, "a", 1, 5), (6.7, "b", 2, 10), (10.7, "c", 2, 16)):
        rect(c, x - 0.06 * w, 2.1, x + 0.06 * w, 5.0, colour=METAL, width=0.9, fill=tint(METAL, 0.4))
        s = 0.36 * load ** (1 / 3)
        c.polygon([(x - 0.75 * s, 2.1 - s), (x + 0.75 * s, 2.1 - s), (x + 0.5 * s, 2.1), (x - 0.5 * s, 2.1)], fill=tint(PULL, 0.75), color=PULL, width=1.1)
        words(c, x, 0.75, f"{load} kg")
        words(c, x - 0.45, 3.9, rf"\textbf{{{name}}}", pos="left")
        words(c, x + 0.3, 3.9, f"{w} mm wide", pos="right", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, the widths ten times too large")
