"""A1, Chapter 8, fig:rdx-winkler. The five stations of the method of Winkler. The colours are about real."""

from _a1_08 import BLUE, IODINE, RUST, STRUT, W, bottle, flakes, flask, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.35
WORDS = (("white:", "it falls out"), ("brown:", "oxygen is fixed"), ("clear and brown:", "iodine is free"), ("blue:", "starch is in"), ("clear:", "all is counted"))


@figure("a1-08-winkler-chain", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five vessels in a row. A closed bottle with white flakes, a closed bottle with brown flakes, a closed bottle with a clear brown liquid, an open flask "
            "with a blue liquid, and an open flask with a clear liquid.")
def chain(c):
    page(c, FULL, H)
    for k, words in enumerate(WORDS):
        x = W / 10 * (2 * k + 1)
        if k < 2:
            bottle(c, x, 1.55, 1.95, "#F4F6F4" if k == 0 else "#EAE3D8")
            flakes(c, x, 1.55, 1.95, "#FFFFFF" if k == 0 else RUST, "#9AA39B" if k == 0 else "#3E240F", n=130, seed=5 + k, size=0.05, sunk=0.4 if k == 0 else 0.6)
        elif k == 2:
            bottle(c, x, 1.55, 1.95, IODINE)
        else:
            flask(c, x, 1.55, 1.7, 0.62, BLUE if k == 3 else "#EDF4F7")
        lines(c, x, 0.7, words)
        c.text((x, 5.62), STRUT + str(k + 1), color="mutedtext")
        if k < 4:
            c.arrow((x + 1.17, 3.75), (x + 1.54, 3.75), color="muted", width=1.0)
