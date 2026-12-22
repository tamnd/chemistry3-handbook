"""S13, Chapter 7, fig:roo-d-has-more-leaves. Two of the five d clouds of hydrogen. On the web all five turn."""

from _s13 import page
from _s13_07 import field, looks, spot, turned

from chb.figlib import FULL, figure


@figure("s13-07-d-has-more-leaves", size=(FULL, 2.3), kind="orbital", aspect="equal",
        alt="Two d clouds in space, each with three axes. The left one has four leaves in the shape of a cross. The right one has two "
            "leaves along the upright axis and a ring around the middle.")
def leaves(c):
    page(c, FULL, 2.3)
    w, s = 5.0, 2.55
    for k, (m, turn, tilt, words) in enumerate(((-1, 12, 10, "four leaves"), (0, 30, 18, "two leaves and a ring"))):
        x = 1.0 + 6.5 * k
        field(c, x, 0.72, w, w)
        dots = looks(1500, 60 + k, 3, 2, m)
        turned(c, (x + w / 2, 0.72 + w / 2), dots[abs(dots).max(axis=1) < 0.82], s, turn=turn, tilt=tilt, axes=2.1, size=1.0)
        spot(c, x + w / 2, 0.72 + w / 2)
        c.text((x + w / 2, 0.3), words, pos="center")
