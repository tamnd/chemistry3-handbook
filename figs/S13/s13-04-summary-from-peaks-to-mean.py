"""S13, Chapter 4, fig:iso-summary-from-peaks-to-mean. From the peaks to the number on the wall, and back."""

from _s13 import page
from _s13_04 import MEAN
from _s13_tags import INKS, box, link

from chb.figlib import FULL, figure


@figure("s13-04-summary-from-peaks-to-mean", size=(FULL, 2.4), kind="map",
        alt="Three boxes in a row with arrows: the peaks, with their masses and heights; the shares, how many of a hundred atoms; the mean on the wall, "
            "35.45. An arrow goes back from the mean to the shares, with the words only if there are two isotopes and you know both masses.")
def way(c):
    page(c, FULL, 2.4)
    y = 4.2
    a = box(c, 1.95, y, 3.3, 1.5, ["the peaks:", "place and height"], colour=INKS[2])
    b = box(c, 6.7, y, 3.3, 1.5, ["the shares:", "76 and 24 in 100"], colour=INKS[1])
    d = box(c, 11.45, y, 3.3, 1.5, ["the wall:", "35.45"], colour=MEAN, strong=True)
    link(c, a, b)
    link(c, b, d)
    c.text((4.3, 5.3), "read", pos="center", color="mutedtext")
    c.text((9.1, 5.3), "each mass counts with its share", pos="center", color="mutedtext")
    c.path([(11.45, 3.4), (11.45, 2.3), (6.7, 2.3), (6.7, 3.4)], color="ink", width=0.9, arrow="->")
    c.text((9.1, 1.85), "how far along the road?", pos="center", color="mutedtext")
    c.text((9.1, 1.3), "only with two isotopes and both masses", pos="center", color="mutedtext")
