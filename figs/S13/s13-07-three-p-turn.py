"""S13, Chapter 7, fig:roo-three-p-turn. The three p clouds of hydrogen, one along each axis. On the web they turn."""

from _s13 import page
from _s13_07 import field, looks, spot, turned

from chb.figlib import FULL, figure

CLOUDS = [("x", 1), ("y", -1), ("z", 0)]


@figure("s13-07-three-p-turn", size=(FULL, 2.0), kind="orbital", aspect="equal",
        alt="Three clouds of dots in space, each with two halves and the same three axes. The first lies along the x axis, which points "
            "toward you, the second along the y axis to the right, and the third along the z axis upward.")
def three(c):
    page(c, FULL, 2.0)
    w, s = 4.15, 3.6
    for k, (name, m) in enumerate(CLOUDS):
        x = 0.05 + 4.6 * k
        field(c, x, 0.75, w, w)
        dots = looks(800, 40 + k, 2, 1, m)
        turned(c, (x + w / 2, 0.75 + w / 2), dots[abs(dots).max(axis=1) < 0.45], s, turn=35, tilt=20, axes=1.75, size=1.0)
        spot(c, x + w / 2, 0.75 + w / 2)
        c.text((x + w / 2, 0.32), f"along ${name}$", pos="center")
