"""S13, Chapter 3, fig:zed-read-a-symbol. The symbol of an ion of chlorine cut into its parts."""

from _s13 import page
from _s13_tags import INKS, part

from chb.figlib import FULL, figure


@figure("s13-03-read-a-symbol", size=(FULL, 1.85), kind="map",
        alt=("The symbol of a chloride ion, large. Above on the left stands 35, the protons and neutrons together. Below on the left "
             "stands 17, the protons. Above on the right stands a minus: one electron more than protons. The letters Cl are the "
             "element."))
def read(c):
    page(c, FULL, 1.85)
    x, y = 6.7, 2.3
    c.label((x, y), r"\scalebox{3.2}{$\mathrm{Cl}$}", pos="center", math=False)
    c.label((x - 1.0, y + 0.62), r"\scalebox{1.7}{$35$}", pos="center", math=False)
    c.label((x - 1.0, y - 0.55), r"\scalebox{1.7}{$17$}", pos="center", math=False)
    c.label((x + 1.0, y + 0.65), r"\scalebox{1.9}{$-$}", pos="center", math=False)
    part(c, (x - 1.0, y + 0.62), "A, the mass number: p and n", (4.6, 3.9), colour=INKS[4], gap=0.45)
    part(c, (x - 1.0, y - 0.55), "Z, the proton number: p", (4.6, 0.8), colour=INKS[3], gap=0.45)
    part(c, (x + 1.0, y + 0.65), "the charge: 17 − 18 = −1", (8.7, 3.9), colour=INKS[2], gap=0.35)
    part(c, (x + 0.45, y - 0.25), "the element", (8.7, 0.8), colour=INKS[0], gap=0.3)
