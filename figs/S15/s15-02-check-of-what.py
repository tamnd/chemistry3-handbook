"""S15, Chapter 2, fig:doz-check-of-what. Five molecules of carbon dioxide, 0.1 mol each."""

from _s15 import page

from chb.figlib import chem as ch
from chb.figlib import figure

SIZE = (4.5, 1.5)


@figure("s15-02-check-of-what", size=SIZE, kind="particles",
        alt="A box with five molecules of carbon dioxide. Each has one dark ball of carbon in the middle and a red ball of oxygen on both sides. Beside the box: each molecule stands for 0.1 mol.")
def five(c):
    page(c, *SIZE)
    ch.box(c, 0.15, 0.2, 7.6, 3.6)
    for k, (x, y) in enumerate(((1.6, 2.75), (5.7, 2.95), (3.85, 1.9), (1.75, 0.95), (6.1, 1.1))):
        ch.molecule(c, (x, y), "CO2", r=0.36, turn=(12, -18, 75, -10, 25)[k])
    c.text((9.6, 2.4), "each molecule", pos="center")
    c.text((9.6, 1.95), "stands for", pos="center")
    c.label((9.6, 1.4), r"0.1\ \mathrm{mol}", pos="center")
