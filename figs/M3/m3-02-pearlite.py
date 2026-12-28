"""M3, Chapter 2, Section 2.5. Pearlite under an electron microscope."""

# names
from _m3 import page

from chb.figlib import FULL, figure, photo
# end

H = 3.55


@figure("m3-02-pearlite", size=(FULL, H), kind="photograph",
        alt="Photograph from an electron microscope. Most of it is covered by fields of fine bright and dark stripes that run in different directions. Between them lie some smooth dark fields. A bar at the edge is 5 micrometres.")
def draw(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/pearlite-in-steel"), width=11.4, at=(1.03, 8.95), bar=False, credit=False)
