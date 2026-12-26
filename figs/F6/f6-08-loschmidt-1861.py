"""F6, Chapter 8, fig:smo-loschmidt-photo. Drawings 182 to 187 on plate 4 of Loschmidt's book of 1861."""

from _f6_08 import FULL, SOURCE, W, arrow, canvas, figure, say

from chb.figlib import photo

COLOURS = "real"
S = (W - 0.4) / 2190                                 # centimetres for one pixel


@figure("f6-08-loschmidt-1861", size=(FULL, 1.1), aspect="auto", kind="photograph",
        alt="Six drawings in a row with the numbers 182 to 187. 182 is six large circles that touch, and 183 is ten. 184 is one very large circle. 185 is the same circle with six small ones around it. In 186 and 187 double circles stand at its side.")
def plate(c):
    canvas(c, FULL, 1.1)
    top = 2.72
    photo.show(c, photo.read("photos/loschmidt-1861-plate-4"), W - 0.4, (0.2, top), credit=False)
    for u, words, shift in ((130, "six carbon atoms?", 0.55), (1052, "the kernel", -0.35), (1285, "benzene", 0.25)):
        x = 0.2 + S * u
        arrow(c, (x + shift, 0.6), (x, 1.2), SOURCE)
        say(c, x + shift, 0.32, words, color=SOURCE)
