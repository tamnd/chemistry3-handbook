"""P3, Chapter 3, fig:tab-parts. The parts of the calorimeter of Dickinson, a photograph from his paper."""

from _p3_03 import page

from chb.figlib import FULL, figure, photo

W = 0.8 * FULL


@figure("p3-03-parts-of-1915", size=(W, 3.45), aspect="auto", kind="photograph",
        alt="A black and white photograph of the parts of a calorimeter with letters: a tall coil T, two flat heating coils M and H, the bucket C with its "
            "handle L, and the thick steel vessel B.")
def parts(c):
    page(c, W, 3.45)
    d = photo.show(c, photo.read("photos/dickinson-calorimeter"), 10.1, at=(0.33, 8.6), bar=False)
    for at, text in (((256, 189), "T"), ((447, 417), "C"), ((571, 428), "B")):
        d.label(at, text)
