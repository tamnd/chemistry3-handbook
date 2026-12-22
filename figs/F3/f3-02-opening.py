"""F3, Chapter 2, fig:usi-opening. What the flight needed, what the sum said, and what was in the tanks."""

from _f3_02 import BELIEVED, GOOD, LATER, NEED, POINT, REAL, tint

from chb.figlib import WIDE, figure

ROWS = (("needed", NEED, "22,300 kg", GOOD), ("the sum said", BELIEVED, "22,447", LATER), ("in the tanks", REAL, "about 10,200 kg", POINT))
assert round(REAL, -2) == 10200


@figure("f3-02-opening", size=(WIDE, 1.55), kind="drawing",
        alt="Three bars. The first says needed, 22,300 kilograms. The second, almost equal, says that the sum gave 22,447, without a "
            "unit. The third is less than half as long: about 10,200 kilograms were in the tanks.")
def opening(c):
    for k, (name, value, words, colour) in enumerate(ROWS):
        y, x = -1.05 * k, 9.0 * value / NEED
        c.polygon([(0, y - 0.36), (x, y - 0.36), (x, y + 0.36), (0, y + 0.36)], color=colour, width=0.9, fill=tint(colour, 0.72))
        c.text((-0.2, y), name, pos="left", gap=0, color=colour)
        c.text((x + 0.2, y), words, pos="right", gap=0, color=colour)
