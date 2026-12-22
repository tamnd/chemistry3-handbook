"""P1, Chapter 3, fig:lim-two-recipes. A sandwich and a reaction are both recipes that count pieces."""

from _p1_03 import WATERS, sandwich, slice_of_bread, slice_of_cheese

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"

ALT = ("Two rows. Upper row: two slices of bread and one slice of cheese, an arrow, one sandwich. Lower row: two "
       "molecules of hydrogen and one of oxygen, an arrow, two molecules of water.")


@figure("p1-03-two-recipes", size=(FULL, 1.75), alt=ALT, kind="particles")
def two_recipes(c):
    for y in (0.0, 2.0):
        c.text((3.35, y), "+")
        c.arrow((6.0, y), (7.4, y))
    for x in (0.5, 1.9):
        slice_of_bread(c, x, 2.0, 1.15)
        ch.molecule(c, (x, 0), "H2", r=0.42, turn=20 if x > 1 else -25)
    slice_of_cheese(c, 4.7, 2.0, 1.15)
    ch.molecule(c, (4.7, 0), "O2", r=0.42, turn=15)
    sandwich(c, 8.7, 2.0, 1.3)
    for x, t in ((8.5, 0), (10.2, 200)):
        ch.molecule(c, (x, 0), "H2O", r=0.42, turn=t)
    c.text((12.0, 2.0), "bread 2, cheese 1", pos="right", gap=0)
    left, right = WATERS
    c.label((12.0, 0), ch.terms(left) + r" \to " + ch.terms(right), pos="right", gap=0)
