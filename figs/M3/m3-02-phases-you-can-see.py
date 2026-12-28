"""M3, Chapter 2, Section 2.5. The polished face of a granite."""

# names
from _m3 import page

from chb.figlib import FULL, figure, photo
# end

H = 2.85


@figure("m3-02-phases-you-can-see", size=(FULL, H), kind="photograph",
        alt="Photograph of polished granite. Whitish and grey patches of some millimetres lie close together, with smaller black patches between them.")
def draw(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/granite-bianco-sardo"), width=12.6, at=(0.43, 7.15), bar=False, credit=False)
