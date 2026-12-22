"""F4, Chapter 4, fig:cpx-wave. The Great Wave of Hokusai, a print with Prussian blue."""

from _f4_tags import page

from chb.figlib import WIDE, figure, photo


@figure("f4-04-blue-in-paint", size=(WIDE, 3.0), aspect="auto", kind="photograph",
        alt="A Japanese print. A high wave with white foam curls over three long boats, and a small white mountain stands far away. "
            "The water is dark blue and light blue.")
def blue_in_paint(c):
    page(c, WIDE, 3.0)
    p = photo.read("photos/great-wave-hokusai")
    photo.show(c, p, 10.0, at=(0.35, 7.45), credit=False)
