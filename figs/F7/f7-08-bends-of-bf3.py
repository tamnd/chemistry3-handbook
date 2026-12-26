"""F7, Chapter 8, fig:wig-bends-bf3. The three bends of boron trifluoride, two in the plane and one out of it."""

from _f7 import page, row
from _f7_08 import MODES, STRETCH, pattern

from chb.figlib import FULL, figure

THREE = ((2.2, 0, "top", (0, 0), 1.0), (6.7, 1, "top", (0, 0), 1.0), (11.2, 2, "side", (20, 24), 1.0))


@figure("f7-08-bends-of-bf3", size=(FULL, 2.4), kind="drawing",
        alt="Boron trifluoride three times. In the first two pictures one sees it from above, and all arrows lie in its plane: they belong to the row E with one line, at 480. In the third picture one sees it from the side. The boron atom goes up and the three fluorine atoms go down: row A2 with two lines, at 691.")
def three(c):
    page(c, FULL, 2.4)
    for x, k, look, (turn, tilt), s in THREE:
        assert MODES["bf3"][k].row == ("E'", "E'", "A2''")[k]
        pattern(c, "bf3", k, (x, 3.65), 1.05 * s, 0.8, turn=turn, tilt=tilt, look=look, width=1.9)
        c.label((x + 0.8, 0.5), row(MODES["bf3"][k].row), pos="center", color=STRETCH)
        c.label((x - 0.4, 0.5), str((480, 480, 691)[k]), pos="center")
    c.text((4.45, 1.15), "in the plane", size="small")
    c.text((11.2, 1.15), "out of the plane", size="small")
