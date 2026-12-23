"""S13, Chapter 10, fig:tre-slide-along-the-oxides. The still picture of interactive/slide-along-the-oxides: the first oxide of row 3."""

from _s13 import page, tile
from _s13_10 import JUICE, cup, kind

from chb.figlib import FULL, figure

COLOURS = "real"
NAMES = "Na Mg Al Si P S Cl".split()


@figure("s13-10-slide-along-the-oxides", size=(FULL, 2.0), kind="drawing",
        alt="A row of seven cards from sodium to chlorine, with an arrow at sodium. Below, a cup with yellow cabbage juice and the line Na2O plus H2O gives 2 NaOH. "
            "Beside it stands: a base.")
def slide(c):
    page(c, FULL, 2.0)
    for i, s in enumerate(NAMES):
        tile(c, 1.4 + 1.55 * i, 3.6, s, kind(s), w=1.25, h=1.15)
    c.arrow((2.02, 2.85), (2.02, 3.45), width=1.6, color="accent")
    cup(c, 1.35, 0.6, 1.35, 1.95, JUICE[13], strong=0.1)
    c.label((4.0, 1.85), r"\mathrm{Na_2O} + \mathrm{H_2O} \rightarrow 2\,\mathrm{NaOH}", pos="right", size="large")
    c.text((4.0, 1.0), "a strong base: the juice is yellow", pos="right")
