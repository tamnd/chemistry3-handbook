"""S14, Chapter 5, fig:une-problem-colour-map. Three computed colour maps without their names, for @exr:une-map-without-names."""

from _s14_05 import page, words
from _s14_05m import molecule, scale
from chb.figlib import FULL, figure

COLOURS = "real"
THREE = [("ch3cl", "A"), ("bf3", "B"), ("so2", "C")]


@figure("s14-05-problem-colour-map", size=(FULL, 2.6), kind="drawing",
        alt="Three coloured clouds without names, with the scale from minus 2 volts in blue to plus 2 volts in red. A has two unequal ends: a "
            "blue ball with a pale tip, and a red part. B has three equal corners and a red middle. C is bent, with two blue corners and "
            "a red place at the tip.")
def maps(c):
    page(c, FULL, 2.6)
    for x, (name, letter) in zip((2.4, 6.6, 11.0), THREE, strict=True):
        molecule(c, name, (x, 4.3), 0.0056)
        words(c, (x, 1.85), rf"\textbf{{{letter}}}")
    scale(c, 3.6, 9.4, 0.8)
