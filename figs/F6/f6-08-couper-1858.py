"""F6, Chapter 8, fig:smo-couper-photo. Four formulas on page 114 of Couper's paper of August 1858."""

from _f6_08 import FULL, canvas, figure

from chb.figlib import photo

COLOURS = "real"


@figure("f6-08-couper-1858", size=(0.86 * FULL, 2.3), aspect="auto", kind="photograph",
        alt="A piece of a printed page. Formic acid: C with dotted lines to O and O H, to O 2, and to H. Acetic acid and propionic acid: two and three letters C one below the other with dotted lines between them. Glycol: two C, each with O, O H and H 2.")
def old(c):
    canvas(c, 0.86 * FULL, 2.3)
    top = 5.8
    photo.show(c, photo.read("photos/couper-1858-page-114"), 11.2, (0.19, top), credit=False)
