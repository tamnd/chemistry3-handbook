"""E1, Chapter 7, fig:bak-gluten-strands. A photograph of a wet dough that is pulled apart, from General Views."""

from _e1_07 import page, pointer

from chb.figlib import WIDE, figure, photo

H = 2.45


@figure("e1-07-gluten-strands", size=(WIDE, H), kind="photograph",
        alt="Photograph of a pale, wet dough. Many thin threads run from the piece at the top to the dough at the bottom, and at their feet they join to a net with holes.")
def gluten_strands(c):
    page(c, WIDE, H)
    q = photo.show(c, photo.read("photos/gluten-strands"), 6.5, at=(0.2, 5.95))
    pointer(c, q.p((640, 330)), (7.1, 4.0), "threads")
    pointer(c, q.p((620, 640)), (7.1, 2.0), "a net with holes")
