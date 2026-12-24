"""F7, Chapter 8, fig:wig-give-the-row. Three vibrations of formaldehyde without their rows, for the check."""

from _f7 import page
from _f7_08 import MODES, Y, Z, pattern

from chb.figlib import FULL, figure

THREE = (("A", 0, "B1"), ("B", 5, "B2"), ("C", 2, "A1"))


@figure("f7-08-check-give-the-row", size=(FULL, 2.3), kind="drawing",
        alt="Formaldehyde three times in the plane of the page, with the oxygen atom at the top. In A both hydrogen atoms have a dot in a ring and the carbon atom has a cross in a ring. In B both hydrogen atoms go to the right and the carbon atom goes to the left a little. In C both hydrogen atoms go up and outward and the carbon atom goes up a little.")
def three(c):
    page(c, FULL, 2.3)
    for k, (word, mode, r) in enumerate(THREE):
        x = 3.0 + 4.3 * k
        assert MODES["formaldehyde"][mode].row == r
        pattern(c, "formaldehyde", mode, (x, 3.1), 1.3, 0.95, size=1.2, width=2.0)
        c.text((x, 0.45), word, tick=True)
    o = (0.45, 1.6)
    for tip, word, color, at in (((1.2, 1.6), "y", Y, (1.42, 1.6)), ((0.45, 2.35), "z", Z, (0.45, 2.6))):
        c.arrow(o, tip, color=color, width=1.4)
        c.label(at, word, pos="center", size="small", color=color)
