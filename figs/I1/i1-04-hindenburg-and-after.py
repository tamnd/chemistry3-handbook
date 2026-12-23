"""I1, Chapter 4, Section 5: the photograph of the Hindenburg on 6 May 1937. It is in the public domain: photos/hindenburg-1937."""

from _i1_04 import page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i1-04-hindenburg-and-after", size=(0.85 * FULL, 3.55), kind="photograph",
        alt="A grey photograph taken at night. A long airship hangs over a field with its rear in flames, and fire stands high over it. Its nose "
            "points up to the left or right against the dark sky. A mast stands beside it, and small figures are on the ground.")
def hindenburg(c):
    page(c, 0.85 * FULL, 3.55)
    photo.show(c, photo.read("photos/hindenburg-1937"), width=10.6, at=(0.42, 8.9), bar=False, credit=True)
