"""M3, Chapter 11, Section 11.5. Round grains of a metal powder that have grown together at their points of contact."""

# names
from _m3 import page

from chb.figlib import FULL, figure, photo
# end

H = 2.9


@figure("m3-11-sinter-bridges", size=(FULL, H), kind="photograph",
        alt="A grey picture from an electron microscope. Four or more round grains touch each other. Where two of them touch there is a short thick neck with a dark line in it, and between three grains there is a dark gap with three corners. A bar marks 10 micrometres.")
def draw(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/sinter-bridges"), width=8.0, at=(2.73, 7.2), bar=False, credit=False)
