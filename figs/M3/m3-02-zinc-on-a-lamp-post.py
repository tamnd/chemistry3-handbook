"""M3, Chapter 2, Section 2.2. The zinc skin of a hand rail."""

# names
from _m3 import page

from chb.figlib import FULL, figure, photo
# end

H = 3.55


@figure("m3-02-zinc-on-a-lamp-post", size=(FULL, H), kind="photograph",
        alt="Photograph of a grey metal skin with large patches that have sharp edges. Each patch has its own shade of grey and fine lines in its own direction.")
def draw(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/zinc-on-a-hand-rail"), width=11.6, at=(0.93, 8.85), bar=False, credit=False)
