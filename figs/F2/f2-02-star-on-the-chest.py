"""F2, Chapter 2, fig:lbl-star-on-the-chest. The health hazard sign: harm that comes late, and harm that comes at once."""

from _f2_ghs import pictogram
from _f2_label import MARK, left

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-02-star-on-the-chest", size=(FULL, 1.75), kind="drawing",
        alt="The sign with a person and a star on the chest. Beside it two groups of statements. After many contacts or after years: Causes "
            "damage to organs through prolonged or repeated exposure; May cause cancer. After one contact: Causes damage to organs; May be "
            "fatal if swallowed and enters airways.")
def star(c):
    c.view(0, 13.4, 0, 4.4)
    pictogram(c, 2.2, 2.2, 2.1, "GHS08")
    c.segment((5.0, 2.45), (13.2, 2.45), color="muted", width=0.6)
    left(c, 5.0, 4.05, "after many contacts, or after years", size="normalsize", color=MARK)
    left(c, 5.0, 3.45, ["Causes damage to organs through prolonged or", "repeated exposure.   May cause cancer."])
    left(c, 5.0, 1.95, "after one contact", size="normalsize", color=MARK)
    left(c, 5.0, 1.35, ["Causes damage to organs.", "May be fatal if swallowed and enters airways."])
