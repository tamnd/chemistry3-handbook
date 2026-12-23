"""S2, Chapter 5, fig:stm-breath-in-winter. One breath of Sam on a cold day: a large white cloud, a small one, nothing."""

from _s2 import Art, page, strip
from _s2_05 import breath, head, winter

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-breath-in-winter", size=(FULL, 2.8), kind="story",
        alt="Three pictures of Sam with a hat in the snow. One: he breathes out, and a large white cloud is before his mouth. Two: the white cloud is small. Three: no "
            "cloud is there any more, and Sam looks at the empty place.")
def breath_in_winter(c):
    page(c, FULL, 2.8)
    for k, b in enumerate(strip(c, 3, FULL, 2.8)):
        winter(c, b, 1.6, k + 1)
        a = head(c, (b[0] + 1.3, b[1] + 3.02), 1.0, mood="o" if k < 2 else "smile")
        breath(Art(c, a.T([(0.28, 4.58)])[0], 1.22), 2 - k)
