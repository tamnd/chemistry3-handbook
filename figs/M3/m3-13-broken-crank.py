"""M3, Chapter 13, Section 13.1. The broken face of a pedal crank."""

# names
from _m3 import page

from chb.figlib import FULL, figure, photo
# end

H = 3.6


@figure("m3-13-broken-crank", size=(FULL, H), kind="photograph",
        alt="Photograph of the broken end of a pedal crank of a bicycle, seen from the end. The lower quarter of the face is dark and smooth and has fine curved lines. The rest is bright and rough. A small picture in the corner shows the whole arm of the crank.")
def draw(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/broken-pedal-crank"), width=9.5, at=(1.98, 8.95), bar=False, credit=False)
