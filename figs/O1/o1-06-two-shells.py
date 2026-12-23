"""O1, Chapter 6, fig:mir-shells. Two shells of one kind of snail, wound to the right and to the left."""

from _o1_06 import page

from chb.figlib import FULL, figure, photo

W = FULL * 0.85


@figure("o1-06-two-shells", size=(W, 3.35), aspect="auto", kind="photograph",
        alt="Two striped snail shells on dark earth, points up. The opening of the left shell is at the righ"
            "t of its axis, and the opening of the right shell is at the left.")
def two_shells(c):
    page(c, W, 3.35)
    p = photo.read("photos/snail-shells-left-right")
    wide, high = 8.9, 8.9 * p.height / p.width
    assert high < 2.54 * 3.35
    photo.show(c, p, wide, at=((2.54 * W - wide) / 2, 1.27 * 3.35 + high / 2), credit=False)
