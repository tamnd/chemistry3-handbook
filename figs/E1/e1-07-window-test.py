"""E1, Chapter 7, fig:bak-window-test. A photograph of a dough that is pulled to a thin skin, by Klaklaklak."""

from _e1_07 import page, pointer

from chb.figlib import WIDE, figure, photo

H = 2.85


@figure("e1-07-window-test", size=(WIDE, H), kind="photograph",
        alt="Photograph of two hands that hold a yellow dough over a steel bowl. Between the hands the dough is a thin skin, and the white coat behind it shines through.")
def window_test(c):
    page(c, WIDE, H)
    q = photo.show(c, photo.read("photos/dough-window"), 5.8, at=(0.2, 7.0))
    pointer(c, q.p((350, 440)), (6.5, 4.6), "the thin skin: light")
    c.text((6.5, 4.1), "comes through", pos="right", gap=2)
    pointer(c, q.p((430, 660)), (6.5, 1.8), "the thick dough")
