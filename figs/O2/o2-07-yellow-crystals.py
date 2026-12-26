"""O2, Chapter 7, fig:ald-crystals. A photograph: yellow crystals of the dienone with a benzene ring at each end."""

from _o2_07 import FULL, page

from chb.figlib import figure, photo

W = 9.3
H = W * 610 / 1052 / 2.54


@figure("o2-07-yellow-crystals", size=(0.7 * FULL, H + 0.03), aspect="auto", kind="photograph",
        alt="A heap of small pale yellow crystals on a white ground. Many are thin flakes, and some of them shine in the light.")
def crystals(c):
    page(c, 0.7 * FULL, H + 0.03)
    photo.show(c, photo.read("photos/dienone-crystals"), W, at=(0.06, 2.54 * H + 0.04), credit=False)
