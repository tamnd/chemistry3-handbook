"""S2, Chapter 5, fig:stm-cloud-over-tea. The white cloud over Grandfather's tea ends in the air, because the drops at its top evaporate."""

from _s2 import Art, away, floor, number, page, person, strip, table
from _s2_05 import cup
from _s2_steam import PLUME, PUFF, whitecloud

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-05-cloud-over-tea", size=(FULL, 3.1), kind="story",
        alt="Three pictures of Grandfather with a cup of hot tea on the middle of his table. One: a white cloud goes up from the cup. Two: a small piece of the cloud is "
            "higher up. Three: the small piece cannot be seen any more, and a dashed arrow shows the way of its water into the air.")
def cloud_over_tea(c):
    page(c, FULL, 3.1)
    for k, b in enumerate(strip(c, 3, FULL, 3.1)):
        x, y = b[0], b[1]
        floor(c, b, 1.0)
        number(c, (x + 0.5, b[3] - 0.5), k + 1)
        person(c, "grandfather", (x + 1.2, y + 1.0), 0.56, left=None, right=(1.15, 2.4), look=(1.0, (-0.5, 0.2, 0.4)[k]), legs=False)
        table(c, x + 0.2, x + 4.05, y + 2.45, 0.75, leg=y + 0.4)
        a = Art(c, (x + 2.85, y + 2.0), 0.62)
        cup(a)
        whitecloud(a.sub((-0.05, 1.3), 0.9), PLUME[: (7, 5, 5)[k]])
        if k == 1:
            whitecloud(a.sub((0.35, 3.95), 0.75), PUFF)
        if k == 2:
            away(Art(c, (x + 2.95, y + 4.35)), (0, 0), 1.7)
