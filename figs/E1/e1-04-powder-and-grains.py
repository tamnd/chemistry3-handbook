"""E1, Chapter 4, fig:sun-powder. A heap of zinc oxide by eye, and grains of titanium dioxide in an electron microscope."""

from _e1_04 import page, say

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("e1-04-powder-and-grains", size=(FULL, 2.25), kind="photograph",
        alt="Left: a heap of a white powder on a grey ground. Right: a picture in grey of many round grains that hang together in clumps.")
def powder(c):
    page(c, FULL, 2.25)
    photo.show(c, photo.read("photos/zinc-oxide-powder"), 5.0, (0.4, 5.6), credit=False)
    photo.show(c, photo.read("photos/titanium-dioxide-nanoparticles"), 6.8, (6.2, 5.6), credit=False)
    say(c, 2.9, 0.95, "zinc oxide, by eye")
    say(c, 9.6, 0.95, "titanium dioxide, by electrons")
    say(c, 2.7, 0.4, "Photograph: Chemicalinterest, public domain", "mutedtext", "center", "scriptsize")
    say(c, 9.3, 0.4, "Photograph: Oregon State University, CC BY-SA 2.0", "mutedtext", "center", "scriptsize")
