"""S13, Chapter 11, fig:fam-cut-sodium. Sodium with fresh faces, and lithium that floats on oil."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-11-cut-sodium", size=(FULL, 2.65), kind="photograph",
        alt="Two photographs. On the left three pieces of a grey metal with flat, shining faces and marks of a knife. On the right a piece of silvery metal floats at the top of a clear liquid in a glass.")
def cut(c):
    page(c, FULL, 2.65)
    photo.show(c, photo.read("photos/sodium-pieces"), 6.3, at=(0.2, 6.0))
    photo.show(c, photo.read("photos/lithium-paraffin"), 6.6, at=(6.8, 6.0))
    c.text((3.3, 6.4), "sodium, cut with a knife", pos="center")
    c.text((10.1, 6.4), "lithium floats on oil", pos="center")
