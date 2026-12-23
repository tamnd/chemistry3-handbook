"""O1, Chapter 6, fig:mir-old-polarimeter. A polarimeter of a museum."""

from _o1_06 import page

from chb.figlib import FULL, figure, photo

W = FULL * 0.75


@figure("o1-06-old-polarimeter", size=(W, 2.85), aspect="auto", kind="photograph",
        alt="A brass and black metal device on two legs. A box stands in the middle, a brass tube at each si"
            "de of it, and at the right a large round disc with a scale.")
def old_polarimeter(c):
    page(c, W, 2.85)
    p = photo.read("photos/polarimeter-belgrade")
    wide, high = 9.6, 9.6 * p.height / p.width
    assert high < 2.54 * 2.85
    photo.show(c, p, wide, at=((2.54 * W - wide) / 2, 1.27 * 2.85 + high / 2), credit=False)
