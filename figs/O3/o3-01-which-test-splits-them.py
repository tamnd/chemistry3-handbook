"""O3, Chapter 1: which test splits them."""

from _o3_01 import MODELS, box, lines, link, page, way

from chb.figlib import FULL, figure


@figure("o3-01-which-test-splits-them", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three boxes in a triangle: one step, a balance then a slow step, and a dead end beside the way. On the line between "
            "the first and the second, and on the line between the first and the third, stands: take much B, does the rate bend? On "
            "the line between the second and the third stands: look at the first moments, does the product start at once?")
def which_test_splits_them(c):
    page(c, FULL, 2.5)
    a = box(c, 2.0, 5.3, 3.2, 1.2, ["one step"], MODELS["A"], strong=True)
    b = box(c, 11.55, 5.3, 3.4, 1.2, ["a balance, then", "a slow step"], MODELS["C"], strong=True)
    d = box(c, 6.8, 0.85, 3.4, 1.2, ["a dead end", "beside the way"], MODELS["B"], strong=True)
    link(c, a, b, back=True)
    link(c, a, d, back=True)
    link(c, b, d, back=True)
    lines(c, 6.72, 5.3 + 0.62, ["Take much B."])
    lines(c, 6.72, 5.3 - 0.36, ["Does the rate bend?"])
    lines(c, 2.25, 2.75, ["Take much B.", "Does the rate", "bend?"])
    lines(c, 11.35, 2.75, ["Look at the start.", "Does the product", "come at once?"])
