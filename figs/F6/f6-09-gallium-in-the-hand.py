"""F6, Chapter 9, fig:crd-gallium-hand. Crystals of gallium, a photograph with its author and licence."""

from _f6_09 import GREY, figure, say

from chb.figlib import photo

CRYSTALS = photo.read("photos/gallium-crystals")


@figure("f6-09-gallium-in-the-hand", size=(3.29, 2.6), aspect="auto", kind="photograph", alt="A cluster of crystals of gallium with bright flat faces, like steps of polished silver.")
def crystals(c):
    photo.show(c, CRYSTALS, width=8.2, bar=False, credit=False)
    say(c, 0, -5.8, ["Photograph: Foobar, Wikimedia Commons,", "CC BY-SA 3.0"], pos="right", color=GREY)
