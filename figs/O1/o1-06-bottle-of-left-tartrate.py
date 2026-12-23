"""O1, Chapter 6, fig:mir-bottle. The left-turning tartrate of Pasteur in its bottle."""

from _o1_06 import page

from chb.figlib import FULL, figure, photo

W = FULL * 0.75


@figure("o1-06-bottle-of-left-tartrate", size=(W, 3.6), aspect="auto", kind="photograph",
        alt="A glass bottle with a cork. White crystals lie on its floor. An orange label has a French text "
            "in handwriting.")
def bottle_of_left_tartrate(c):
    page(c, W, 3.6)
    p = photo.read("photos/left-tartrate-bottle")
    wide, high = 5.9, 5.9 * p.height / p.width
    assert high < 2.54 * 3.6
    photo.show(c, p, wide, at=((2.54 * W - wide) / 2, 1.27 * 3.6 + high / 2), credit=False)
