"""S14, Chapter 11, fig:gia-data-lab. Empty axes for the length of the bond and the hardness."""

from _s14_11 import STRUT, page

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("s14-11-data-lab-carbon", size=(WIDE, 2.7), kind="graph",
        alt="Empty axes with a grid. Lower axis: length of the bond from 130 to 250 pm. Upright axis: hardness of Mohs from 0 to 10.")
def data_lab(c):
    page(c, WIDE, 2.7)
    f = ph.Frame(c, (130, 250), (0, 11), box=(1.1, 1.3, 10.3, 5.9))
    f.axes("", "", xticks=list(range(140, 250, 20)), yticks=[0, 2, 4, 6, 8, 10], over=(0.2, 0.15))
    c.text((5.7, 0.35), STRUT + "length of the bond in pm")
    c.text((1.0, 6.45), STRUT + "hardness of Mohs", pos="right", gap=0)
